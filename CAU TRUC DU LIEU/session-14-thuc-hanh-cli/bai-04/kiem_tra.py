"""Tự kiểm tra bài làm. Chạy trong thư mục của bài: python kiem_tra.py

Các mục đầu kiểm tra hàm nghiệp vụ; mục cuối chạy main.py, tự gõ lần lượt các phím trong KEYS
(cuối tệp) và kiểm tra các dòng thông báo bắt buộc xuất hiện đúng thứ tự. Không sửa tệp này.
"""
import os as _os
import subprocess as _sp
import sys as _sys
import threading as _threading


def run_limited(task, seconds, message):
    """Chạy task tối đa seconds giây; quá giờ thì mục kiểm tra CHƯA ĐẠT với lời nhắn message."""
    box, errors = [], []

    def target():
        try:
            box.append(task())
        except BaseException as error:
            errors.append(error)

    worker = _threading.Thread(target=target, daemon=True)
    worker.start()
    worker.join(seconds)
    if errors:
        raise errors[0]
    assert box, message
    return box[0]


def run_cli(seconds=10):
    """Chạy python main.py, tự gõ các phím trong KEYS (mỗi dòng một lần Enter); trả về toàn bộ chữ in ra."""
    keys = "\n".join(KEYS) + "\n"
    env = dict(_os.environ, PYTHONIOENCODING="utf-8")
    try:
        r = _sp.run([_sys.executable, "main.py"], input=keys, capture_output=True, text=True,
                    encoding="utf-8", timeout=seconds, env=env)
    except _sp.TimeoutExpired:
        raise AssertionError("main.py không dừng: kiểm tra chức năng Thoát và vòng lặp menu")
    if "NotImplementedError" in r.stderr:
        raise NotImplementedError
    assert "Traceback" not in r.stderr, "main.py dừng vì lỗi: " + r.stderr.strip().split("\n")[-1]
    return r.stdout


def appear_in_order(out, lines):
    """Mỗi dòng trong lines phải xuất hiện trong out, theo đúng thứ tự."""
    pos = 0
    for line in lines:
        k = out.find(line, pos)
        assert k >= 0, f'không thấy "{line}" (hoặc xuất hiện sai thứ tự)'
        pos = k + len(line)


import inspect
from quet_ve import make_show, scan, refund, arrived_line, not_arrived


def raises(kind, message, task):
    try:
        task()
    except kind as error:
        assert str(error) == message, f'báo "{error}", cần "{message}"'
        return
    raise AssertionError(f'phải báo {kind.__name__}("{message}")')


def body_of(func):
    """Mã của hàm sau docstring (để kiểm tra ràng buộc cách làm)."""
    return inspect.getsource(func).split('"""', 2)[-1]


def check_scan():
    t, s = make_show(), set()
    assert scan(t, s, " lt1001 ") == "F07" and s == {"LT1001"}
    raises(ValueError, "Vé LT1001 đã quét, ghế F07", lambda: scan(t, s, "LT1001"))
    raises(ValueError, "Vé không thuộc suất chiếu này: LT9999", lambda: scan(t, s, "lt9999"))
    assert s == {"LT1001"} and arrived_line(t, s) == "Đã vào 1/8 khách"


def check_refund():
    t, s = make_show(), set()
    scan(t, s, "LT1001")
    assert refund(t, s, "lt1003") == "G01" and "LT1003" not in t
    raises(ValueError, "Vé đã quét, không hoàn được", lambda: refund(t, s, "LT1001"))
    raises(ValueError, "Vé không thuộc suất chiếu này: LT1003", lambda: refund(t, s, "LT1003"))
    raises(ValueError, "Vé không thuộc suất chiếu này: LT1003", lambda: scan(t, s, "LT1003"))
    assert arrived_line(t, s) == "Đã vào 1/7 khách"


def check_not_arrived():
    t, s = make_show(), set()
    for code in ("LT1002", "LT1005", "LT1006", "LT1007", "LT1008"):
        scan(t, s, code)
    assert not_arrived(t, s) == ["LT1001 (F07)", "LT1003 (G01)", "LT1004 (G02)"]
    for code in ("LT1001", "LT1003", "LT1004"):
        scan(t, s, code)
    assert not_arrived(t, s) == [] and arrived_line(t, s) == "Đã vào 8/8 khách"


def check_big_show():
    t = {"LT%06d" % i: "Z%05d" % i for i in range(100000)}
    s = set()
    seats = run_limited(lambda: [scan(t, s, "LT%06d" % i) for i in range(0, 100000, 2)], 2, "50.000 lần quét phải xong trong 2 giây")
    assert len(seats) == 50000 and len(not_arrived(t, s)) == 50000
    assert "for " not in body_of(scan), "scan: không duyệt danh sách vé"


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        "Mời vào, ghế F07.", "Lỗi: Vé LT1001 đã quét, ghế F07", "Lỗi: Vé không thuộc suất chiếu này: LT2001",
        "Mời vào, ghế G01.", "Đã hoàn vé, ghế H10 được mở bán lại.", "Lỗi: Vé đã quét, không hoàn được",
        "Đã vào 2/7 khách", "Chưa vào: LT1002 (F08), LT1004 (G02), LT1006 (H11), LT1007 (A01), LT1008 (A02)",
        "Lựa chọn không hợp lệ.", "Lỗi: Vé không thuộc suất chiếu này: LT1005",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.", "Đã vào 2/7 khách. Đóng cửa phòng chiếu!",
    ])


CHECKS = [
    ("Quét vé, vé quét hai lần, vé lạ", check_scan),
    ("Hoàn vé chưa quét", check_refund),
    ("Danh sách chưa vào theo thứ tự bán", check_not_arrived),
    ("Suất chiếu 100.000 vé, quét không duyệt danh sách", check_big_show),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    'LT1001',
    '1',
    'lt1001',
    '1',
    'LT2001',
    '1',
    'lt1003',
    '2',
    'LT1005',
    '2',
    'LT1003',
    '3',
    '1',
    '3',
    '2',
    '3',
    '9',
    '1',
    'LT1005',
    '8',
    '4',
]


if __name__ == "__main__":
    passed = 0
    for name, check in CHECKS:
        try:
            check()
            print("ĐẠT      |", name)
            passed += 1
        except NotImplementedError:
            print("CHƯA LÀM |", name)
        except AssertionError as error:
            print("CHƯA ĐẠT |", name, "-", error)
        except Exception as error:
            print("LỖI      |", name, "-", type(error).__name__, error)
    print(f"Kết quả: {passed}/{len(CHECKS)} mục đạt")
