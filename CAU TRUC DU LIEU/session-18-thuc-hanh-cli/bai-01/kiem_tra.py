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
import don_giao
from don_giao import make_sources, check_code, add_order, merge_orders, earliest


def check_add():
    a, b = make_sources()
    assert check_code(" lc1010 ") == "LC1010"
    for bad in ("LC101", "LX1010", "LC10a0", ""):
        raises(ValueError, "Mã đơn phải có dạng LC và 4 chữ số", lambda: check_code(bad))
    assert add_order(a, b, "lc1008", "11:15") == "LC1008" and a[-1] == ("11:15", "LC1008")
    raises(ValueError, "Mã đơn đã có: LC1002", lambda: add_order(a, b, "lc1002", "12:00"))
    raises(ValueError, "Giờ giao không được sớm hơn đơn cuối của kho (13:20)", lambda: add_order(b, a, "LC1009", "13:00"))
    raises(ValueError, "Giờ giao phải có dạng HH:MM từ 06:00 đến 22:00", lambda: add_order(b, a, "LC1009", "22:30"))
    empty = []
    assert add_order(empty, a, "LC2000", "06:00") == "LC2000"
    assert len(a) == 4 and len(b) == 4


def check_merge():
    a, b = make_sources()
    sa, sb = list(a), list(b)
    rows, count = merge_orders(a, b)
    assert rows == [("07:45", "LC1002"), ("08:00", "LC1001"), ("09:30", "LC1003"), ("09:30", "LC1004"),
                    ("10:00", "LC1005"), ("11:15", "LC1006"), ("13:20", "LC1007")]
    assert count == 6, f"số phép so sánh {count}, cần 6"
    assert a == sa and b == sb, "không được sửa hai kho"
    out, c = merge_orders([], b)
    assert out == b and out is not b and c == 0
    assert merge_orders([], []) == ([], 0)
    same = merge_orders([("09:00", "LC0001")], [("09:00", "LC0002")])[0]
    assert same == [("09:00", "LC0001"), ("09:00", "LC0002")], "cùng giờ: kho A trước"
    no_builtin_sort(don_giao)


def check_earliest_big():
    a, b = make_sources()
    assert earliest(a, b, " 3 ") == [("07:45", "LC1002"), ("08:00", "LC1001"), ("09:30", "LC1003")]
    for bad in ("0", "8", "-1", "x", ""):
        raises(ValueError, "Số đơn phải từ 1 đến 7", lambda: earliest(a, b, bad))
    rng = random.Random(18)
    big_a = sorted(("%02d:%02d" % (rng.randint(6, 21), rng.randint(0, 59)), "LC%05d" % k) for k in range(100000))
    big_b = sorted(("%02d:%02d" % (rng.randint(6, 21), rng.randint(0, 59)), "LB%05d" % k) for k in range(100000))
    out, count = run_limited(lambda: merge_orders(big_a, big_b), 2, "trộn 200.000 đơn phải xong trong 2 giây")
    assert [t for t, _ in out] == sorted(t for t, _ in big_a + big_b) and count < 200000


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        "Kho A (Quận 1):", "3. 11:15 | LC1006", "Kho B (Thủ Đức):", "4. 13:20 | LC1007",
        "Đã thêm LC1008 vào kho A", "Lỗi: Mã đơn đã có: LC1004", "Lỗi: Giờ giao không được sớm hơn đơn cuối của kho (13:20)",
        "Lỗi: Kho phải là A hoặc B", "Lỗi: Mã đơn phải có dạng LC và 4 chữ số",
        "1. 07:45 | LC1002", "3. 09:30 | LC1003", "4. 09:30 | LC1004", "Tổng 8 đơn, 7 phép so sánh",
        "2. 08:00 | LC1001", "Lỗi: Số đơn phải từ 1 đến 8",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", "Đang có 8 đơn. Tạm biệt!",
    ])


CHECKS = [
    ("Kiểm tra mã, thêm đơn giữ kho đã xếp", check_add),
    ("Trộn hai kho: thứ tự, cùng giờ, số phép so sánh, không sửa kho", check_merge),
    ("k đơn sớm nhất; trộn 200.000 đơn", check_earliest_big),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    'A',
    'lc1008',
    '12:00',
    '2',
    'b',
    'LC1004',
    '14:00',
    '2',
    'B',
    'LC1009',
    '12:30',
    '2',
    'C',
    '2',
    'A',
    'LC10',
    '10:00',
    '3',
    '4',
    '2',
    '4',
    '9',
    '7',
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
