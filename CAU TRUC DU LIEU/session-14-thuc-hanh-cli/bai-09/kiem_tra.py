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


import inspect, random
import bao_cao_giao_dich as m
from bao_cao_giao_dich import make_transactions, report_slow, report_fast, add_transaction, parse_k, workload, benchmark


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


def check_sample():
    tx = make_transactions()
    assert report_fast(tx, 2) == [("KH01", 3, 1000000), ("KH02", 3, 270000)]
    assert report_fast(tx, 1) == report_slow(tx, 1) == [("KH01", 3, 1000000), ("KH02", 3, 270000), ("KH03", 1, 50000), ("KH04", 1, 1000000)]
    assert report_fast(tx, 4) == [] and report_fast([], 1) == []
    for bad in (0, -1, 2.5, "2"):
        raises(ValueError, "Ngưỡng phải là số nguyên từ 1 trở lên", lambda: report_fast(tx, bad))


def check_same_as_old():
    rng = random.Random(9)
    for _ in range(300):
        tx = [(rng.choice(["kh1", "KH1 ", "KH2", "kh3", "KH4"]), rng.randint(-2, 5) * 1000) for _ in range(rng.randint(0, 20))]
        k = rng.randint(1, 4)
        assert report_fast(tx, k) == report_slow(tx, k)
    src = body_of(report_fast)
    assert "report_slow" not in src and src.count("for ") <= 2, "report_fast: một lượt qua dữ liệu, không gọi bản cũ"


def check_add_parse():
    tx = []
    assert add_transaction(tx, " kh0005 ", "250000") == "KH0005" and tx == [("KH0005", 250000)]
    for bad in ("KX0005", "KH1", "KH1234567", "KH12a4"):
        raises(ValueError, "Mã khách phải là KH và 2 đến 6 chữ số", lambda: add_transaction(tx, bad, "1000"))
    for bad in ("0", "-5", "1.5", ""):
        raises(ValueError, "Số tiền phải là số nguyên dương", lambda: add_transaction(tx, "KH01", bad))
    assert parse_k(" 3 ") == 3
    raises(ValueError, "Ngưỡng phải là số nguyên từ 1 trở lên", lambda: parse_k("ba"))


def check_fast():
    data = workload(400000)
    rows = run_limited(lambda: report_fast(data, 4), 2, "400.000 giao dịch phải xong trong 2 giây")
    assert len(rows) == 100000 and rows[0] == ("KH00000", 4, sum(1000 + i % 7 for i in (0, 100000, 200000, 300000)))


def check_cli():
    out = run_cli(60)
    appear_in_order(out, [
        "Đang có 10 giao dịch.", "KH01: 3 giao dịch, 1.000.000đ", "KH02: 3 giao dịch, 270.000đ", "Lỗi: Ngưỡng phải là số nguyên từ 1 trở lên",
        "Đã thêm giao dịch của KH03.", "Lỗi: Mã khách phải là KH và 2 đến 6 chữ số", "Lỗi: Số tiền phải là số nguyên dương",
        "KH03: 2 giao dịch, 150.000đ", "Không có khách nào đạt ngưỡng.", "n | bản cũ (ms) | bản mới (ms)", "8000 |",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", "Đã xuất báo cáo. Tạm biệt!",
    ])


CHECKS = [
    ("Báo cáo trên dữ liệu mẫu, ngưỡng sai", check_sample),
    ("Khớp bản cũ trên 300 bộ ngẫu nhiên; một lượt, không gọi bản cũ", check_same_as_old),
    ("Thêm giao dịch, đọc ngưỡng", check_add_parse),
    ("400.000 giao dịch trong 2 giây", check_fast),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '3',
    '2',
    '3',
    '0',
    '2',
    'kh03',
    '100000',
    '2',
    'KX03',
    '5000',
    '2',
    'KH05',
    '-3',
    '3',
    '2',
    '3',
    '9',
    '4',
    '6',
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
