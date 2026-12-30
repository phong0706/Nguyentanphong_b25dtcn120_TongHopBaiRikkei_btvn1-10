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

import dem_buoc
from dem_buoc import make_prices, linear_steps, binary_steps, worst_case, parse_sizes, step_table


def check_search():
    p = make_prices()
    copy = list(p)
    want = {1250: ((4, 5), (4, 4)), 890: ((0, 1), (0, 4)), 2150: ((9, 10), (9, 3)), 950: ((1, 2), (1, 4)), 1000: ((-1, 10), (-1, 4)), 5000: ((-1, 10), (-1, 3)), 100: ((-1, 10), (-1, 4))}
    for target, (linear, binary) in want.items():
        assert linear_steps(p, target) == linear, f"tuần tự, giá {target}: cần {linear}"
        assert binary_steps(p, target) == binary, f"nhị phân, giá {target}: cần {binary}"
    assert p == copy
    assert linear_steps([], 500) == (-1, 0) and binary_steps([], 500) == (-1, 0)
    assert linear_steps([700], 700) == (0, 1) and binary_steps([700], 700) == (0, 1) and binary_steps([700], 900) == (-1, 1)
    assert binary_steps([5, 5, 5, 5, 5, 5, 5, 5], 5)[0] == 0, "giá trùng: trả vị trí đầu tiên"
    src = body_of(linear_steps) + body_of(binary_steps)
    for word in (" in prices", ".index(", "count("):
        assert word not in src, "tự viết vòng lặp, không dùng in, index, count"
    no_bisect(dem_buoc)
    import random
    rng = random.Random(24)
    for _ in range(400):
        prices = sorted(rng.randint(1, 12) for _ in range(rng.randint(0, 12)))
        target = rng.randint(0, 13)
        want_index = prices.index(target) if target in prices else -1
        index, steps = linear_steps(prices, target)
        assert index == want_index and steps == (want_index + 1 if want_index >= 0 else len(prices)), (prices, target)
        index, steps = binary_steps(prices, target)
        assert index == want_index and steps <= len(prices).bit_length(), (prices, target)


def check_worst_sizes():
    assert worst_case(4) == ([100, 110, 120, 130], 135) and worst_case(1) == ([100], 105) and worst_case(0) == ([], 105)
    prices, target = worst_case(1000)
    assert len(prices) == 1000 and prices == sorted(prices) and linear_steps(prices, target) == (-1, 1000)
    assert parse_sizes("1000 2000 4000") == [1000, 2000, 4000] and parse_sizes(" 1 2 ") == [1, 2] and len(parse_sizes("3 6 12 24 48 96")) == 6
    raises(ValueError, "Cần từ 2 đến 6 kích thước", lambda: parse_sizes("1000"))
    raises(ValueError, "Cần từ 2 đến 6 kích thước", lambda: parse_sizes(""))
    raises(ValueError, "Cần từ 2 đến 6 kích thước", lambda: parse_sizes("1 2 4 8 16 32 64"))
    raises(ValueError, "Kích thước đầu phải là số nguyên từ 1 đến 1000000", lambda: parse_sizes("0 0"))
    raises(ValueError, "Kích thước đầu phải là số nguyên từ 1 đến 1000000", lambda: parse_sizes("abc 2000"))
    raises(ValueError, "Kích thước đầu phải là số nguyên từ 1 đến 1000000", lambda: parse_sizes("1000001 2000002"))
    raises(ValueError, "Mỗi kích thước phải gấp đôi kích thước trước: cần 2000", lambda: parse_sizes("1000 3000"))
    raises(ValueError, "Mỗi kích thước phải gấp đôi kích thước trước: cần 4000", lambda: parse_sizes("1000 2000 x"))


def check_table():
    assert step_table([1000, 2000, 4000, 8000]) == [(1000, 1000, 9), (2000, 2000, 10), (4000, 4000, 11), (8000, 8000, 12)]
    assert step_table([1, 2, 4]) == [(1, 1, 1), (2, 2, 1), (4, 4, 2)] and step_table([]) == []
    got = run_limited(lambda: step_table([500000, 1000000]), 3, "bảng đến 1.000.000 phần tử phải xong trong 3 giây")
    assert got == [(500000, 500000, 18), (1000000, 1000000, 19)]
    prices, target = worst_case(1000000)
    assert run_limited(lambda: [binary_steps(prices, 100 + 10 * k) for k in range(0, 1000000, 50)][-1], 2, "20.000 lượt tìm nhị phân phải xong trong 2 giây")[0] == 999950


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        'Có 10 chuyến',
        'Giá 1250: tuần tự vị trí 5 sau 5 bước | nhị phân vị trí 5 sau 4 bước',
        'Giá 2150: tuần tự vị trí 10 sau 10 bước | nhị phân vị trí 10 sau 3 bước',
        'n = 1000 | tuần tự 1000 bước | nhị phân 9 bước',
        'n = 2000 | tuần tự 2000 bước | nhị phân 10 bước',
        'n = 4000 | tuần tự 4000 bước | nhị phân 11 bước',
        'n = 8000 | tuần tự 8000 bước | nhị phân 12 bước',
        'Gấp đôi n: tuần tự tăng 2.00 lần, nhị phân thêm 1 bước',
        'Giá 1000: tuần tự không có sau 10 bước | nhị phân không có sau 4 bước',
        'Giá 890: tuần tự vị trí 1 sau 1 bước | nhị phân vị trí 1 sau 4 bước',
        'Lỗi: Giá vé phải là số nguyên từ 1 đến 99999',
        'Lỗi: Mỗi kích thước phải gấp đôi kích thước trước: cần 2000',
        'Lỗi: Cần từ 2 đến 6 kích thước',
        'n = 250000 | tuần tự 250000 bước | nhị phân 17 bước',
        'n = 500000 | tuần tự 500000 bước | nhị phân 18 bước',
        'n = 1000000 | tuần tự 1000000 bước | nhị phân 19 bước',
        'Gấp đôi n: tuần tự tăng 2.00 lần, nhị phân thêm 1 bước',
        'Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.',
        'Tạm biệt!',
    ])


CHECKS = [
    ("Hai cách tìm: vị trí đầu tiên, số bước, danh sách rỗng, không dùng hàm có sẵn", check_search),
    ("Trường hợp xấu nhất, đọc các kích thước gấp đôi", check_worst_sizes),
    ("Bảng số bước đến 1.000.000 phần tử", check_table),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    '1250',
    '2',
    '2150',
    '3',
    '1000 2000 4000 8000',
    '2',
    '1000',
    '2',
    '890',
    '2',
    'abc',
    '3',
    '1000 3000',
    '3',
    '1000',
    '3',
    '250000 500000 1000000',
    '5',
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
