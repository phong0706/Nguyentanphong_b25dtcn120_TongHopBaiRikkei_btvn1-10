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


def no_builtin_sort(module):
    src = open(module.__file__, encoding="utf-8").read().split('"""', 2)[-1]
    assert "sorted(" not in src and ".sort(" not in src, "không dùng sort(), sorted()"

import hang_cho_pha
from hang_cho_pha import make_orders, check_time, add_order, insertion_view, selection_view, serve, bench


def check_add():
    o = make_orders()
    assert add_order(o, "ch106", " 08:03 ", " Matcha ") == "CH106" and o[-1] == ("CH106", "08:03", "Matcha")
    raises(ValueError, "Mã đơn đã có: CH101", lambda: add_order(o, "ch101", "08:00", "X"))
    for bad in ("CH10", "TC101", "CH1A1"):
        raises(ValueError, "Mã đơn phải có dạng CH và 3 chữ số", lambda: add_order(o, bad, "08:00", "X"))
    for bad in ("06:59", "22:01", "8:05", "08:61", "x"):
        raises(ValueError, "Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00", lambda: check_time(bad))
    raises(ValueError, "Tên món không được để trống", lambda: add_order(o, "CH109", "09:00", " "))
    assert len(o) == 6


def check_views():
    o = make_orders()
    snapshot = list(o)
    expected = ["CH101", "CH104", "CH102", "CH103", "CH105"]
    assert [x[0] for x in insertion_view(o)] == expected and [x[0] for x in selection_view(o)] == expected
    assert o == snapshot
    no_builtin_sort(hang_cho_pha)


def check_serve():
    o = make_orders()
    assert serve(o) == ("CH101", "08:05", "Cà phê sữa đá") and serve(o)[0] == "CH104" and len(o) == 3
    for _ in range(3):
        serve(o)
    raises(ValueError, "Không có đơn chờ", lambda: serve(o))


def check_bench():
    small = run_limited(lambda: bench(1000), 20, "đo quá lâu")
    large = run_limited(lambda: bench(2000), 20, "đo quá lâu")
    assert small[0] == 1000 and large[3] > small[3] > 8000
    assert large[2] / small[2] > 2.5, "Selection: n gấp đôi thì thời gian phải tăng gần 4 lần"
    assert large[1] < large[2] / 5, "Insertion trên hàng chờ gần xếp phải nhanh hơn Selection nhiều lần"


def check_cli():
    out = run_cli(90)
    appear_in_order(out, [
        "1. 08:05 | CH101 | Cà phê sữa đá", "3. 08:07 | CH102 | Trà đào", "Đã nhận CH106",
        "Lỗi: Mã đơn đã có: CH101", "Lỗi: Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00",
        "Mời nhận CH106: Matcha (đặt lúc 08:03)", "Mời nhận CH101: Cà phê sữa đá (đặt lúc 08:05)",
        "n | Insertion (ms) | Selection (ms) | bản chép (byte)", "4000 |",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", "Còn 4 đơn chờ. Tạm biệt!",
    ])


CHECKS = [
    ("Nhận đơn, kiểm tra dữ liệu", check_add),
    ("Hai cách xếp cùng kết quả trên bản chép", check_views),
    ("Phục vụ đơn sớm nhất, hàng trống", check_serve),
    ("Chức năng đo: thời gian và bộ nhớ", check_bench),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    'ch106',
    '08:03',
    'Matcha',
    '2',
    'CH101',
    '08:10',
    'Trà sữa',
    '2',
    'CH107',
    '6:30',
    'Espresso',
    '3',
    '3',
    '4',
    '8',
    '5',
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
