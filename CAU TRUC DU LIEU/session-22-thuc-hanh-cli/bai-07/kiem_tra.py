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


def code_names(source):
    """Các tên (NAME) trong mã, bỏ qua chuỗi và chú thích."""
    import io
    import tokenize
    return [t.string for t in tokenize.generate_tokens(io.StringIO(source).readline) if t.type == tokenize.NAME]


def no_bisect(module):
    names = code_names(open(module.__file__, encoding="utf-8").read())
    assert "bisect" not in names and "insort" not in names, "không dùng module bisect (tự viết tìm kiếm nhị phân)"


def no_scan(func, *words):
    src = body_of(func)
    for w in ("for ", "while ", " in ") + words:
        assert w not in src, f"không duyệt cả list ({w.strip()})"

import random
from dem_cach_ghep import make_prices, count_pairs_v1, count_pairs_v2, choose, count_many, benchmark


def ref(prices, voucher):
    return sum(1 for i in range(len(prices)) for j in range(i + 1, len(prices)) if prices[i] + prices[j] == voucher)


def check_both():
    prices = make_prices()
    copy = list(prices)
    for func in (count_pairs_v1, count_pairs_v2):
        name = func.__name__
        assert func(prices, 200) == 7, name + ": mã 200 có 7 cách (ba giá 120 với hai giá 80 là 6 cách, thêm 150 + 50)"
        assert func(prices, 240) == 3, name + ": ba sản phẩm giá 120 tạo 3 cách ghép"
        assert func(prices, 100) == 0, name + ": chỉ một sản phẩm giá 50, không ghép với chính nó"
        assert func(prices, 160) == 1, name + ": hai sản phẩm giá 80 tạo 1 cách"
        assert func([], 200) == 0 and func([100], 200) == 0 and func([100, 100, 100, 100], 200) == 6
        assert prices == copy, name + " không được sửa list"
    rng = random.Random(22)
    for _ in range(300):
        ps = [rng.randint(1, 8) * 10 for _ in range(rng.randint(0, 12))]
        v = rng.randint(2, 16) * 10
        want = ref(ps, v)
        assert count_pairs_v1(ps, v) == want and count_pairs_v2(ps, v) == want, (ps, v)


def check_choose_many():
    assert choose(" 1 ") is count_pairs_v1 and choose("2") is count_pairs_v2
    for bad in ("3", "", "hai"):
        raises(ValueError, "Giải pháp phải là 1 hoặc 2", lambda: choose(bad))
    prices = make_prices()
    assert count_many(count_pairs_v2, prices, " 200 ; 240;;100") == [(200, 7), (240, 3), (100, 0)]
    calls = []

    def spy(ps, v):
        calls.append(v)
        return -1

    assert count_many(spy, prices, "7; 9") == [(7, -1), (9, -1)] and calls == [7, 9], "count_many phải dùng hàm được truyền vào"
    raises(ValueError, "Chưa nhập mã giảm giá nào", lambda: count_many(count_pairs_v2, prices, " ; "))
    raises(ValueError, "Mã thứ 2: Mã giảm giá phải là số nguyên từ 1 đến 100000", lambda: count_many(count_pairs_v2, prices, "200; 0"))


def check_fast():
    prices = [(k % 500) + 1 for k in range(200000)]
    got = run_limited(lambda: count_pairs_v2(prices, 501), 2, "giải pháp 2 với 200.000 sản phẩm phải xong trong 2 giây: duyệt một lượt")
    assert got == 400 * 400 * 250
    src = body_of(count_pairs_v2)
    assert src.count("for ") == 1 and "while " not in src, "giải pháp 2 chỉ có một vòng lặp"
    rows = benchmark((200, 400))
    assert [r[0] for r in rows] == [200, 400] and all(len(r) == 3 and r[1] > 0 and r[2] > 0 for r in rows)


def check_cli():
    out = run_cli(120)
    lines = [
        'Có 10 sản phẩm',
        'Mã 200: 7 cách ghép',
        'Mã 240: 3 cách ghép',
        'Lỗi: Giải pháp phải là 1 hoặc 2',
        'Đang dùng giải pháp 1',
        'Mã 100: 0 cách ghép',
        'Mã 200: 7 cách ghép',
        'Mã 240: 3 cách ghép',
        'Mã 160: 1 cách ghép',
        'Lỗi: Mã giảm giá phải là số nguyên từ 1 đến 100000',
        'Lỗi: Mã thứ 2: Mã giảm giá phải là số nguyên từ 1 đến 100000',
        'Lỗi: Chưa nhập mã giảm giá nào',
        'Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.',
        'n | giải pháp 1 (ms) | giải pháp 2 (ms)',
        'Tạm biệt!',
    ]
    appear_in_order(out, lines[:-1] + ["n=2000 |", lines[-1]])


CHECKS = [
    ("Hai giải pháp cùng kết quả: giá trùng, không ghép với chính nó, rỗng, không sửa list", check_both),
    ("Chọn giải pháp, đếm cho nhiều mã, mã sai", check_choose_many),
    ("Giải pháp 2: 200.000 sản phẩm trong 2 giây, một vòng lặp; bảng đo", check_fast),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '3',
    '200',
    '3',
    '240',
    '2',
    '3',
    '2',
    '1',
    '3',
    '100',
    '4',
    '200; 240; 160',
    '3',
    '0',
    '4',
    '200; abc',
    '4',
    ';',
    '9',
    '5',
    '6',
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
