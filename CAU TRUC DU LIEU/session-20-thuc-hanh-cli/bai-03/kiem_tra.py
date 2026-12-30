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
import loc_gia
from loc_gia import make_catalog, check_price, in_range, below, at_least, suggest, add_product


def codes_of(rows):
    return [r[1] for r in rows]


def check_filters():
    c = make_catalog()
    copy = list(c)
    assert codes_of(in_range(c, 3990000, 8990000)) == ["NK1002", "NK1005", "NK1001", "NK1004", "NK1008"], "hai đầu khoảng phải được tính"
    assert codes_of(in_range(c, 4000000, 6000000)) == [] and in_range(c, 0, 200000000) == c
    assert codes_of(in_range(c, 2490000, 2490000)) == ["NK1007"]
    raises(ValueError, "Khoảng giá không hợp lệ: 9.000.000đ - 3.000.000đ", lambda: in_range(c, 9000000, 3000000))
    assert codes_of(below(c, 3990000)) == ["NK1007"] and below(c, 0) == []
    assert codes_of(at_least(c, 12990000)) == ["NK1003", "NK1006"] and at_least(c, 30000000) == []
    assert in_range([], 0, 10) == [] and below([], 5) == [] and at_least([], 5) == []
    out = in_range(c, 0, 200000000)
    assert out is not c, "trả list mới"
    assert c == copy
    for func in (in_range, below, at_least, suggest):
        src = body_of(func)
        assert "for " not in src and "while " not in src, func.__name__ + " phải dùng bisect, không vòng lặp"


def check_suggest_add():
    c = make_catalog()
    best, nxt = suggest(c, 8990000)
    assert best[1] == "NK1008" and nxt[1] == "NK1003"
    assert suggest(c, 9000000)[0][1] == "NK1008"
    assert suggest(c, 2000000) == (None, c[0]) and suggest(c, 30000000) == (c[-1], None)
    assert suggest([], 5) == (None, None)
    assert check_price(" 3.990.000 ") == 3990000
    for bad in ("-1", "200000001", "3,5", "x", ""):
        raises(ValueError, "Giá phải là số nguyên từ 0 đến 200000000", lambda: check_price(bad))
    codes = {r[1] for r in c}
    assert add_product(c, codes, "3.990.000", "nk1009", " Quạt điều hòa ") == ((3990000, "NK1009", "Quạt điều hòa"), 3)
    assert codes_of(c)[1:4] == ["NK1002", "NK1005", "NK1009"] and "NK1009" in codes
    assert add_product(c, codes, "0", "NK1010", "Ổ cắm")[1] == 0
    raises(ValueError, "Mã sản phẩm đã có: NK1001", lambda: add_product(c, codes, "100", "nk1001", "x"))
    raises(ValueError, "Mã sản phẩm phải có dạng NK và 4 chữ số", lambda: add_product(c, codes, "100", "NK10", "x"))
    raises(ValueError, "Tên sản phẩm phải có từ 1 đến 40 ký tự", lambda: add_product(c, codes, "100", "NK1011", ""))
    assert len(c) == 10 and c == sorted(c)


def check_big():
    rng = random.Random(20)
    c = sorted((rng.randrange(0, 50000000, 1000), "NK%05d" % k, "SP") for k in range(100000))
    prices = [r[0] for r in c]
    qs = []
    for _ in range(20000):
        a, b = rng.randrange(50000000), rng.randrange(50000000)
        qs.append((min(a, b), max(a, b)))
    res = run_limited(lambda: [len(in_range(c, a, b)) for a, b in qs[:2000]] + [suggest(c, a)[0] for a, _ in qs], 2,
                      "truy vấn trên 100.000 sản phẩm phải xong trong 2 giây")
    for (a, b), got in zip(qs[:5], res[:5]):
        assert got == sum(1 for p in prices if a <= p <= b)


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        "8. NK1006 | Laptop văn phòng | 24.990.000đ", "Có 8 sản phẩm",
        "1. NK1002 | Máy lọc không khí | 3.990.000đ", "5. NK1008 | Điều hòa 1HP | 8.990.000đ", "Có 5 sản phẩm",
        "Lỗi: Khoảng giá không hợp lệ: 9.000.000đ - 3.000.000đ", "Có 1 sản phẩm", "Có 2 sản phẩm",
        "Lỗi: Lựa chọn lọc phải từ 1 đến 4", "Vừa túi tiền nhất: NK1008 | Điều hòa 1HP | 8.990.000đ",
        "Rẻ nhất vượt ngân sách: NK1003 | Tivi 55 inch | 12.990.000đ", "Vừa túi tiền nhất: không có",
        "Lỗi: Giá phải là số nguyên từ 0 đến 200000000", "Đã thêm NK1009 ở vị trí 4", "Lỗi: Mã sản phẩm đã có: NK1001",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", "Danh mục có 9 sản phẩm. Tạm biệt!",
    ])


CHECKS = [
    ("Lọc trong khoảng, dưới, từ mức giá: hai đầu, giá trùng, khoảng ngược, rỗng; không vòng lặp", check_filters),
    ("Gợi ý theo ngân sách, kiểm tra giá, thêm sản phẩm đúng chỗ", check_suggest_add),
    ("Truy vấn trên 100.000 sản phẩm trong 2 giây", check_big),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    '1',
    '3.990.000',
    '8990000',
    '2',
    '1',
    '9000000',
    '3000000',
    '2',
    '2',
    '3990000',
    '2',
    '3',
    '12990000',
    '2',
    '7',
    '3',
    '8990000',
    '3',
    '2000000',
    '3',
    '-5',
    '4',
    '3990000',
    'nk1009',
    'Quạt điều hòa',
    '4',
    '100000',
    'NK1001',
    'Bàn ủi',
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
