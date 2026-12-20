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
import giao_dich_lon
from giao_dich_lon import SlowLedger, Ledger, make_ledger, benchmark


def outcome(task):
    try:
        return task()
    except ValueError as error:
        return "Lỗi: " + str(error)


def check_sample():
    led = make_ledger()
    assert led.top("4") == [("GD0002", 980000000, "09:16:30"), ("GD0003", 150000000, "08:59:59"),
                            ("GD0001", 150000000, "09:15:00"), ("GD0004", 42000000, "10:00:00")]
    assert led.add("gd0005", "150000000", "08:59:59") == 3
    raises(ValueError, "Mã giao dịch đã có: GD0001", lambda: led.add("GD0001", "5000", "11:00:00"))
    raises(ValueError, "Số giao dịch phải từ 1 đến 5", lambda: led.top("6"))
    assert led.remove(" gd0002 ") == 980000000 and led.top("1")[0][0] == "GD0003"
    raises(ValueError, "Không có giao dịch GD0002", lambda: led.remove("GD0002"))


def check_same_as_old():
    rng = random.Random(90)
    for _ in range(150):
        old, new = SlowLedger(), Ledger()
        for _ in range(rng.randint(0, 12)):
            op = rng.random()
            code = "GD%04d" % rng.randint(0, 9)
            if op < 0.6:
                args = (code, rng.choice(["1000", "5000", "999", "x", "2000000001", "5000"]), rng.choice(["09:00:00", "08:00:00", "24:00:00", "9:00:00"]))
                assert outcome(lambda: old.add(*args)) == outcome(lambda: new.add(*args))
            elif op < 0.8:
                assert outcome(lambda: old.remove(code)) == outcome(lambda: new.remove(code))
            else:
                k = str(rng.randint(0, 5))
                assert outcome(lambda: old.top(k)) == outcome(lambda: new.top(k))


def check_fast():
    def fill():
        led = Ledger()
        rng = random.Random(91)
        for k in range(5000):
            led.add("GD%04d" % k, str(rng.randint(1, 2000000) * 1000),
                    "%02d:%02d:%02d" % (rng.randint(0, 23), rng.randint(0, 59), rng.randint(0, 59)))
        return led
    led = run_limited(fill, 3, "bản mới: 5.000 giao dịch phải ghi xong trong 3 giây")
    top = led.top("100")
    assert all((-top[k][1], top[k][2], top[k][0]) <= (-top[k + 1][1], top[k + 1][2], top[k + 1][0]) for k in range(99))
    src = body_of(Ledger.add)
    assert "sorted(" not in src and ".sort(" not in src and "SlowLedger" not in src
    rows = benchmark((100, 200))
    assert rows[1][1] > rows[1][2] * 5, "bản mới phải nhanh hơn bản cũ nhiều lần"


def check_cli():
    out = run_cli(60)
    appear_in_order(out, [
        "Đã ghi, đứng hạng 3", "Lỗi: Mã giao dịch đã có: GD0001", "Lỗi: Số tiền phải là số nguyên từ 1000 đến 2000000000",
        "Lỗi: Giờ phải có dạng HH:MM:SS", "1. GD0002 | 980000000 đ | 09:16:30", "3. GD0005 | 150000000 đ | 08:59:59",
        "Lỗi: Số giao dịch phải từ 1 đến 5", "Đã hủy, số tiền 980000000 đ", "Lỗi: Không có giao dịch GD0002",
        "n | bản cũ (ms) | bản mới (ms)", "400 |", "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", "Tạm biệt!",
    ])


CHECKS = [
    ("Bản mới trên bảng mẫu", check_sample),
    ("Cùng kết quả và lỗi với bản cũ trên 150 chuỗi ngẫu nhiên", check_same_as_old),
    ("Bản mới: 5.000 giao dịch trong 3 giây", check_fast),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    'gd0005',
    '150000000',
    '08:59:59',
    '1',
    'GD0001',
    '5000',
    '11:00:00',
    '1',
    'GD0006',
    '500',
    '11:00:00',
    '1',
    'GD0007',
    '3000000',
    '7:30:00',
    '2',
    '3',
    '2',
    '6',
    '3',
    'gd0002',
    '3',
    'GD0002',
    '4',
    '0',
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
