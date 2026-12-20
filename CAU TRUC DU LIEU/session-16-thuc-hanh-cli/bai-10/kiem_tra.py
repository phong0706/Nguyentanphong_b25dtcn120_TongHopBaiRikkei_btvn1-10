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

import random
import ban_chay
from ban_chay import make_sales, slow_report, sales_report, benchmark


def check_sample():
    assert sales_report(make_sales()) == slow_report(make_sales()) == [
        "1. IP15-128: 3 máy", "2. OPPO-A3: 3 máy", "3. SS-A55: 3 máy", "4. RN13: 1 máy",
        "Bỏ qua dòng 4: số lượng 'x' không hợp lệ", "Bỏ qua dòng 6: mã máy trống",
        "Bỏ qua dòng 8: số lượng '0' không hợp lệ"]
    assert sales_report([]) == []


def check_same_random():
    rng = random.Random(100)
    for _ in range(300):
        data = [(rng.choice(["a1", "A1", " b2 ", "C3", "", "d4"]), rng.choice(["1", "2", "0", "-1", "x", " 3 ", "10"]))
                for _ in range(rng.randint(0, 15))]
        snapshot = list(data)
        assert sales_report(data) == slow_report(data)
        assert data == snapshot


def check_fast():
    rng = random.Random(101)
    data = [("M%03d" % rng.randint(0, 199), str(rng.randint(1, 50))) for _ in range(200000)]
    out = run_limited(lambda: sales_report(data), 2, "bản mới: 200.000 dòng bán phải xong trong 2 giây")
    assert len(out) == 200
    src = body_of(sales_report)
    assert "slow_report" not in src and ".count(" not in src and "sorted(" not in src and ".sort(" not in src
    rows = benchmark((200, 400))
    assert rows[1][1] > rows[1][2] * 3, "bản mới phải nhanh hơn bản cũ nhiều lần"


def check_cli():
    out = run_cli(60)
    appear_in_order(out, [
        "1. IP15-128: 3 máy", "Bỏ qua dòng 8: số lượng '0' không hợp lệ", "Đã thêm dòng 10", "Đã thêm dòng 11",
        "1. RN13: 6 máy", "Bỏ qua dòng 11: số lượng '2.5' không hợp lệ", "n | bản cũ (ms) | bản mới (ms)", "2000 |",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.", "Tạm biệt!",
    ])


CHECKS = [
    ("Bản mới trên dữ liệu mẫu", check_sample),
    ("Cùng kết quả với bản cũ trên 300 bộ ngẫu nhiên, không sửa dữ liệu", check_same_random),
    ("Bản mới: 200.000 dòng trong 2 giây", check_fast),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    'rn13',
    '5',
    '2',
    'SS-A55',
    '2.5',
    '1',
    '3',
    '9',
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
