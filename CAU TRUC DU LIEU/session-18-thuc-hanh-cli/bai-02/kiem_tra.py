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
import khuyen_mai
from khuyen_mai import make_items, check_price, add_item, update_price, merge_sort_items, cheapest


def check_add_update():
    items = make_items()
    assert add_item(items, "  Trứng gà 10 quả ", "29000") == "Trứng gà 10 quả" and items[-1] == ("Trứng gà 10 quả", 29000)
    raises(ValueError, "Sản phẩm đã có: BÁNH QUY", lambda: add_item(items, "BÁNH QUY", "1000"))
    raises(ValueError, "Tên sản phẩm không được để trống", lambda: add_item(items, "   ", "1000"))
    for bad in ("999", "5000001", "12.5", "-2000", "abc", ""):
        raises(ValueError, "Giá phải là số nguyên từ 1000 đến 5000000", lambda: add_item(items, "Mới", bad))
    assert update_price(items, "dầu ăn 1l", "48000") == ("Dầu ăn 1L", 52000, 48000)
    raises(ValueError, "Không có sản phẩm Bột giặt", lambda: update_price(items, " Bột giặt ", "10000"))
    assert len(items) == 7


def check_sort():
    items = make_items()
    snapshot = list(items)
    assert merge_sort_items(items) == [("Sữa tươi 1L", 32000), ("Bánh quy", 39000), ("Nước mắm 500ml", 39000),
                                       ("Dầu ăn 1L", 52000), ("Mì gói thùng", 105000), ("Gạo ST25 5kg", 165000)]
    assert items == snapshot, "không được sửa bảng gốc"
    one = [("Muối", 5000)]
    out = merge_sort_items(one)
    assert out == one and out is not one, "một sản phẩm: phải trả list mới"
    assert merge_sort_items([]) == []
    src = body_of(merge_sort_items)
    assert "merge_sort_items(" in src, "phải tự gọi đệ quy (Merge sort)"
    no_builtin_sort(khuyen_mai)


def check_cheapest_and_big():
    items = make_items()
    assert cheapest(items, " 3 ") == [("Sữa tươi 1L", 32000), ("Bánh quy", 39000), ("Nước mắm 500ml", 39000)]
    for bad in ("0", "7", "-1", "x", ""):
        raises(ValueError, "Số sản phẩm phải từ 1 đến 6", lambda: cheapest(items, bad))
    rng = random.Random(2)
    big = [("SP%05d" % k, rng.randint(1, 500) * 1000) for k in range(50000)]
    out = run_limited(lambda: merge_sort_items(big), 3, "50.000 sản phẩm phải xếp xong trong 3 giây")
    assert out == sorted(big, key=lambda p: (p[1], p[0]))


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        "1. Sữa tươi 1L - 32000 đ", "6. Gạo ST25 5kg - 165000 đ", "Đã thêm Trứng gà 10 quả",
        "Lỗi: Sản phẩm đã có: bánh quy", "Lỗi: Giá phải là số nguyên từ 1000 đến 5000000",
        "Đã đổi giá Gạo ST25 5kg: 165000 -> 29000", "1. Gạo ST25 5kg - 29000 đ", "2. Trứng gà 10 quả - 29000 đ",
        "Lỗi: Số sản phẩm phải từ 1 đến 7", "Lỗi: Không có sản phẩm Bột giặt",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", "Đang có 7 sản phẩm. Tạm biệt!",
    ])


CHECKS = [
    ("Thêm, đổi giá, kiểm tra dữ liệu", check_add_update),
    ("Merge sort trên list mới, cùng giá theo tên, không dùng sort", check_sort),
    ("k sản phẩm rẻ nhất; 50.000 sản phẩm", check_cheapest_and_big),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    ' Trứng gà 10 quả',
    '29000',
    '2',
    'bánh quy',
    '30000',
    '2',
    'Muối',
    '500',
    '3',
    'Gạo ST25 5kg',
    '29000',
    '4',
    '2',
    '4',
    '8',
    '3',
    'Bột giặt',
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
