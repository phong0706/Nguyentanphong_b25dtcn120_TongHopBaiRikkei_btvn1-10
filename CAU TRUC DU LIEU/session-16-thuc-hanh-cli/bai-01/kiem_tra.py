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
import bang_gia
from bang_gia import make_items, check_price, add_item, update_price, sort_by_price, cheapest


def check_add_update():
    items = make_items()
    assert add_item(items, "  Bí đỏ ", "15000") == "Bí đỏ" and items[-1] == ["Bí đỏ", 15000]
    raises(ValueError, "Mặt hàng đã có: CÀ CHUA", lambda: add_item(items, "CÀ CHUA", "1000"))
    raises(ValueError, "Tên mặt hàng không được để trống", lambda: add_item(items, "   ", "1000"))
    for bad in ("999", "500001", "12.5", "-2000", "abc", ""):
        raises(ValueError, "Giá phải là số nguyên từ 1000 đến 500000", lambda: add_item(items, "Mới", bad))
    assert update_price(items, "cà chua", "21000") == ("Cà chua", 25000, 21000)
    raises(ValueError, "Không có mặt hàng Bắp cải", lambda: update_price(items, " Bắp cải ", "10000"))
    assert len(items) == 6


def check_sort():
    items = make_items()
    snapshot = [p[:] for p in items]
    assert sort_by_price(items) == [["Hành lá", 8000], ["Cải ngọt", 18000], ["Cà rốt", 22000],
                                    ["Cà chua", 25000], ["Khoai tây", 32000]]
    assert items == snapshot, "không được sửa bảng gốc"
    twins = [["Xà lách", 20000], ["Bầu", 20000], ["Mướp", 20000]]
    assert sort_by_price(twins) == [["Bầu", 20000], ["Mướp", 20000], ["Xà lách", 20000]]
    assert sort_by_price([]) == []
    no_builtin_sort(bang_gia)


def check_cheapest_and_big():
    items = make_items()
    assert cheapest(items, " 2 ") == [["Hành lá", 8000], ["Cải ngọt", 18000]]
    for bad in ("0", "6", "-1", "x", ""):
        raises(ValueError, "Số mặt hàng phải từ 1 đến 5", lambda: cheapest(items, bad))
    rng = random.Random(1)
    big = [["MH%04d" % k, rng.randint(1, 400) * 1000] for k in range(2000)]
    out = run_limited(lambda: sort_by_price(big), 3, "2.000 mặt hàng phải xếp xong trong 3 giây")
    assert [p[1] for p in out] == [p[1] for p in sorted(big, key=lambda p: (p[1], p[0]))]


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        "1. Hành lá - 8000 đ/kg", "5. Khoai tây - 32000 đ/kg", "Đã thêm Bí đỏ",
        "Lỗi: Mặt hàng đã có: hành lá", "Lỗi: Giá phải là số nguyên từ 1000 đến 500000",
        "Đã đổi giá Cà chua: 25000 -> 7000", "1. Cà chua - 7000 đ/kg", "2. Hành lá - 8000 đ/kg",
        "Lỗi: Số mặt hàng phải từ 1 đến 6", "Lỗi: Không có mặt hàng Bắp cải",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", "Đang có 6 mặt hàng. Tạm biệt!",
    ])


CHECKS = [
    ("Thêm, đổi giá, kiểm tra dữ liệu", check_add_update),
    ("Xếp tăng dần trên bản chép, cùng giá theo tên, không dùng sort", check_sort),
    ("k món rẻ nhất; 2.000 mặt hàng", check_cheapest_and_big),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    ' Bí đỏ',
    '15000',
    '2',
    'hành lá',
    '9000',
    '2',
    'Mướp',
    '800',
    '3',
    'Cà chua',
    '7000',
    '4',
    '2',
    '4',
    '7',
    '3',
    'Bắp cải',
    '5000',
    '9',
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
