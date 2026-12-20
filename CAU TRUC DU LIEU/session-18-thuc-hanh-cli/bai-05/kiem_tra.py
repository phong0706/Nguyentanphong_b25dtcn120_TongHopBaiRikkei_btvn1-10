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
import bo_loc
from bo_loc import make_products, parse_criteria, sort_products, add_product


def codes(rows):
    return [r[0] for r in rows]


def check_parse():
    assert parse_criteria(" Giá  Tăng , đánh giá giảm,") == ["giá tăng", "đánh giá giảm"]
    raises(ValueError, "Tiêu chí không hợp lệ: mới nhất", lambda: parse_criteria("giá tăng, Mới nhất"))
    raises(ValueError, "Tiêu chí bị lặp: giá tăng", lambda: parse_criteria("giá tăng, đã bán giảm, GIÁ TĂNG"))
    raises(ValueError, "Tiêu chí mâu thuẫn: giá giảm", lambda: parse_criteria("giá tăng, giá giảm"))
    raises(ValueError, "Tiêu chí không hợp lệ: x", lambda: parse_criteria("x, giá tăng, giá giảm"))
    for bad in ("", " , ,"):
        raises(ValueError, "Cần ít nhất một tiêu chí", lambda: parse_criteria(bad))


def check_sort():
    products = make_products()
    snapshot = [p[:] for p in products]
    assert codes(sort_products(products, ["giá tăng", "đánh giá giảm"])) == ["TK03", "TK06", "TK02", "TK04", "TK01", "TK05"]
    assert codes(sort_products(products, ["đánh giá giảm", "đã bán giảm"])) == ["TK02", "TK01", "TK05", "TK04", "TK03", "TK06"]
    assert codes(sort_products(products, ["giá giảm"])) == ["TK05", "TK01", "TK02", "TK04", "TK03", "TK06"]
    assert codes(sort_products(products, ["đã bán giảm", "giá giảm"])) == ["TK02", "TK03", "TK04", "TK06", "TK01", "TK05"]
    assert codes(sort_products(products, ["tên tăng"])) == codes(sorted(products, key=lambda p: p[1]))
    assert products == snapshot, "không được sửa danh sách gốc"
    out = sort_products([products[0]], ["giá tăng"])
    assert out == [products[0]] and sort_products([], ["giá tăng"]) == []
    src = body_of(sort_products)
    assert "sorted(" in src and ".sort(" not in src


def check_add_big():
    products = make_products()
    assert add_product(products, " Ổ cứng SSD ", "1290", "4.8", "900") == "TK07"
    assert products[-1] == ["TK07", "Ổ cứng SSD", 1290, 4.8, 900]
    assert codes(sort_products(products, ["giá giảm", "đánh giá giảm"]))[:2] == ["TK05", "TK07"]
    raises(ValueError, "Tên sản phẩm không được để trống", lambda: add_product(products, " ", "1", "4.0", "1"))
    for bad in ("0", "100001", "1.5", "x"):
        raises(ValueError, "Giá phải là số nguyên từ 1 đến 100000 (nghìn đồng)", lambda: add_product(products, "A", bad, "4.0", "1"))
    for bad in ("5.1", "0.9", "4", "4.75", "a.b"):
        raises(ValueError, "Đánh giá phải có dạng X.Y từ 1.0 đến 5.0", lambda: add_product(products, "A", "10", bad, "1"))
    raises(ValueError, "Số đã bán phải là số nguyên không âm", lambda: add_product(products, "A", "10", "4.0", "-3"))
    rng = random.Random(5)
    big = [["P%05d" % k, "SP%d" % rng.randint(0, 99), rng.randint(1, 50) * 10, rng.randint(30, 50) / 10, rng.randint(0, 99)]
           for k in range(20000)]
    crit = ["đánh giá giảm", "giá tăng", "đã bán giảm"]
    out = run_limited(lambda: sort_products(big, crit), 2, "20.000 sản phẩm, 3 tiêu chí phải xong trong 2 giây")
    assert codes(out) == codes(sorted(big, key=lambda p: (-p[3], p[2], -p[4])))


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        "1. TK01 | Tai nghe Sony | 890k | 4.8 sao | 1200 đã bán", "Sắp xếp theo: giá tăng > đánh giá giảm",
        "1. TK03 | Bình giữ nhiệt Lock&Lock | 350k | 4.6 sao | 3500 đã bán", "3. TK02 | Sạc dự phòng Anker | 590k | 4.8 sao | 3500 đã bán",
        "Lỗi: Tiêu chí mâu thuẫn: giá giảm", "Lỗi: Tiêu chí không hợp lệ: rẻ nhất", "Lỗi: Cần ít nhất một tiêu chí",
        "Đã đăng bán TK07", "Lỗi: Đánh giá phải có dạng X.Y từ 1.0 đến 5.0", "Sắp xếp theo: đánh giá giảm > đã bán giảm",
        "4. TK07 | Ổ cứng SSD | 1290k | 4.8 sao | 0 đã bán", "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.", "Tạm biệt!",
    ])


CHECKS = [
    ("Đọc chuỗi tiêu chí: chuẩn hóa, sai, lặp, mâu thuẫn, rỗng", check_parse),
    ("Xếp nhiều tiêu chí ổn định, không sửa danh sách", check_sort),
    ("Đăng bán sản phẩm; 20.000 sản phẩm 3 tiêu chí", check_add_big),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    'Giá tăng, đánh giá giảm',
    '2',
    'giá tăng, giá giảm',
    '2',
    'rẻ nhất',
    '2',
    ' ,',
    '3',
    'Ổ cứng SSD',
    '1290',
    '4.8',
    '0',
    '3',
    'Loa JBL',
    '990',
    '4.85',
    '10',
    '2',
    'đánh giá giảm, đã bán giảm',
    '6',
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
