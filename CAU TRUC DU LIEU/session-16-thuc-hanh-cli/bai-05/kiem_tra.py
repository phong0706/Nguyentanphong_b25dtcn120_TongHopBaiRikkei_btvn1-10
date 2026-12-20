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

import xep_san_pham
from xep_san_pham import make_products, add_product, sort_products, bench


def check_add():
    p = make_products()
    assert add_product(p, " dmx115 ", " Ấm siêu tốc ", "450") == "DMX115" and p[-1] == ["DMX115", "Ấm siêu tốc", 450]
    raises(ValueError, "Mã đã có: DMX101", lambda: add_product(p, "dmx101", "X", "100"))
    for bad in ("DMX12", "ABC123", "DMX12A", ""):
        raises(ValueError, "Mã phải có dạng DMX và 3 chữ số", lambda: add_product(p, bad, "X", "100"))
    for bad in ("9", "100001", "1.5", "-5", "x"):
        raises(ValueError, "Giá phải là số nguyên từ 10 đến 100000", lambda: add_product(p, "DMX200", "X", bad))
    raises(ValueError, "Tên sản phẩm không được để trống", lambda: add_product(p, "DMX200", " ", "100"))
    assert len(p) == 6


def check_sort_and_count():
    p = make_products()
    snapshot = [x[:] for x in p]
    expected = ["DMX101", "DMX102", "DMX107", "DMX104", "DMX110"]
    for alg in ("selection", "bubble", "insertion"):
        rows, _ = sort_products(p, alg)
        assert [r[0] for r in rows] == expected, alg
    assert p == snapshot
    assert [sort_products(p, a)[1] for a in ("selection", "bubble", "insertion")] == [10, 9, 7]
    raises(ValueError, "Thuật toán phải là selection, bubble hoặc insertion", lambda: sort_products(p, "heap"))
    no_builtin_sort(xep_san_pham)


def check_count_formula():
    done = [["DMX%03d" % k, "X", k] for k in range(100)]
    rev = done[::-1]
    assert [sort_products(done, a)[1] for a in ("selection", "bubble", "insertion")] == [4950, 99, 99]
    assert [sort_products(rev, a)[1] for a in ("selection", "bubble", "insertion")] == [4950, 4950, 4950]
    assert sort_products([], "bubble") == ([], 0)


def check_bench():
    rows = run_limited(lambda: bench([300, 600]), 20, "đo quá lâu")
    assert [r[0] for r in rows] == [300, 600] and all(len(r) == 4 and all(x > 0 for x in r[1:]) for r in rows)
    assert rows[1][3] / rows[0][3] > 2.2, "insertion trên dữ liệu ngẫu nhiên: n gấp đôi thì thời gian phải tăng rõ (gần 4 lần)"


def check_cli():
    out = run_cli(60)
    appear_in_order(out, [
        "DMX101 | Quạt đứng | 690 nghìn", "DMX102 | Bàn ủi hơi nước | 690 nghìn", "DMX110 | Lò vi sóng | 2190 nghìn",
        "Số phép so sánh: 7", "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.", "Đã thêm DMX115",
        "Lỗi: Mã đã có: DMX101", "Lỗi: Giá phải là số nguyên từ 10 đến 100000", "DMX115 | Ấm siêu tốc | 450 nghìn",
        "Số phép so sánh: 15", "n | selection (ms) | bubble (ms) | insertion (ms)", "2000 |",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.", "Tạm biệt!",
    ])


CHECKS = [
    ("Thêm sản phẩm, kiểm tra dữ liệu", check_add),
    ("Ba thuật toán cho cùng kết quả, đếm đúng", check_sort_and_count),
    ("Số phép so sánh đúng công thức", check_count_formula),
    ("Chức năng đo thời gian", check_bench),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '3',
    '1',
    '5',
    '2',
    'dmx115',
    'Ấm siêu tốc',
    '450',
    '2',
    'DMX101',
    'Quạt trần',
    '900',
    '2',
    'DMX120',
    'Máy lọc nước',
    '5',
    '1',
    '1',
    '3',
    'x',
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
