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

from thu_nho import make_log, peaks_brute, peaks_fast, parse_sales, is_failing, first_failing, shrink


def fails(case):
    return is_failing(peaks_fast, peaks_brute, case)


def check_failing():
    log = make_log()
    assert [fails(c) for c in log] == [False, True, False, True, False]
    assert first_failing(peaks_fast, peaks_brute, log) == 2 and first_failing(peaks_fast, peaks_brute, [log[0], log[2], log[4]]) is None
    assert first_failing(peaks_fast, peaks_brute, []) is None and first_failing(peaks_fast, peaks_brute, log[3:]) == 1

    def sorting(sales):
        sales.sort()
        return 0

    case = [1, 9, 2]
    assert is_failing(sorting, peaks_brute, case) is True and case == [1, 9, 2], "mỗi hàm nhận một bản sao"
    assert is_failing(peaks_brute, sorting, case) is True and case == [1, 9, 2]
    assert parse_sales("20 35 35 28") == [20, 35, 35, 28] and parse_sales(" ") == [] and parse_sales("0 9999") == [0, 9999]
    raises(ValueError, "Doanh số phải là số nguyên từ 0 đến 9999: -4", lambda: parse_sales("12 -4"))
    raises(ValueError, "Doanh số phải là số nguyên từ 0 đến 9999: 10000", lambda: parse_sales("10000"))
    raises(ValueError, "Một bộ có tối đa 40 ngày", lambda: parse_sales("7 " * 41))


def is_subsequence(small, big):
    it = iter(big)
    return all(any(x == y for y in it) for x in small)


def check_shrink():
    log = make_log()
    copy = [list(c) for c in log]
    assert shrink(log[1], fails) == ([35, 35, 22], 11), "bộ 2: thứ tự thử và số lần thử phải đúng như đề"
    assert shrink(log[3], fails) == ([60, 60, 44], 9)
    assert log == copy, "không sửa bộ gốc"
    raises(ValueError, "Bộ dữ liệu không làm bản đang chạy sai", lambda: shrink(log[0], fails))
    raises(ValueError, "Bộ dữ liệu không làm bản đang chạy sai", lambda: shrink([], fails))
    assert shrink([5, 5, 2], fails) == ([5, 5, 2], 3), "bộ đã nhỏ nhất: thử bỏ từng ngày rồi giữ nguyên"
    both = lambda c: 3 in c and 7 in c
    assert shrink([1, 7, 4, 3, 9, 7], both) == ([3, 7], 7), "giữ thứ tự của bộ gốc"
    import random
    rng = random.Random(24)
    for _ in range(300):
        case = [rng.randint(0, 3) for _ in range(rng.randint(0, 9))]
        if not fails(case):
            continue
        small, tries = shrink(case, fails)
        assert fails(small) and is_subsequence(small, case) and tries >= len(small), case
        assert all(not fails(small[:k] + small[k + 1:]) for k in range(len(small))), "bỏ thêm một ngày bất kỳ thì hết sai"


def check_big():
    case = list(range(1, 301)) + [0] + list(range(1, 100))
    small, tries = run_limited(lambda: shrink(case, lambda c: 0 in c), 3, "bộ 400 ngày phải thu nhỏ xong trong 3 giây")
    assert small == [0] and tries == 499


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        '4. [50, 42, 42, 60, 60, 31, 44] | bản đang chạy 1 | bản đối chứng 0 | SAI',
        'Có 5 bộ trong nhật ký',
        'Bộ sai đầu tiên: bộ 2, [20, 35, 35, 28, 40, 22]',
        'Bộ [20, 35, 35, 28, 40, 22] (6 ngày) thu nhỏ còn [35, 35, 22] (3 ngày) sau 11 lần thử',
        'Với bộ nhỏ nhất: bản đang chạy cho 1, bản đối chứng cho 0',
        'Bộ [50, 42, 42, 60, 60, 31, 44] (7 ngày) thu nhỏ còn [60, 60, 44] (3 ngày) sau 9 lần thử',
        'Với bộ nhỏ nhất: bản đang chạy cho 1, bản đối chứng cho 0',
        'Bộ [9, 9, 9, 4, 9, 1] (6 ngày) thu nhỏ còn [9, 9, 1] (3 ngày) sau 8 lần thử',
        'Với bộ nhỏ nhất: bản đang chạy cho 1, bản đối chứng cho 0',
        'Lỗi: Bộ dữ liệu không làm bản đang chạy sai',
        'Lỗi: Bộ dữ liệu không làm bản đang chạy sai',
        'Lỗi: Bộ dữ liệu không làm bản đang chạy sai',
        'Lỗi: Số thứ tự phải từ 1 đến 5',
        'Lỗi: Doanh số phải là số nguyên từ 0 đến 9999: abc',
        'Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.',
        'Tạm biệt!',
    ])


CHECKS = [
    ("Nhận ra bộ sai, tìm bộ sai đầu tiên, truyền bản sao", check_failing),
    ("Thu nhỏ: đúng thứ tự thử, không bỏ thêm được ngày nào, không sửa bộ gốc", check_shrink),
    ("Bộ 400 ngày trong 3 giây", check_big),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    '3',
    '2',
    '3',
    '4',
    '4',
    '9 9 9 4 9 1',
    '3',
    '1',
    '4',
    '12 30 18',
    '4',
    '',
    '3',
    '8',
    '4',
    '12 abc',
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
