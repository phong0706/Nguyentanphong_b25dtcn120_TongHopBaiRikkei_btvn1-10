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

from bang_test import make_cases, points_v1, points_v2, parse_case, add_case, run_table, summary


def check_parse_add():
    assert parse_case("500000 100") == (500000, 100) and parse_case("  1.250.000   250 ") == (1250000, 250) and parse_case("0 0") == (0, 0)
    raises(ValueError, "Dòng test gồm số tiền và điểm mong đợi", lambda: parse_case("500000"))
    raises(ValueError, "Dòng test gồm số tiền và điểm mong đợi", lambda: parse_case(""))
    raises(ValueError, "Dòng test gồm số tiền và điểm mong đợi", lambda: parse_case("1 2 3"))
    raises(ValueError, "Số tiền phải là số nguyên từ 0 đến 100000000", lambda: parse_case("-5 0"))
    raises(ValueError, "Số tiền phải là số nguyên từ 0 đến 100000000", lambda: parse_case("100000001 0"))
    raises(ValueError, "Điểm mong đợi phải là số nguyên từ 0 đến 20000", lambda: parse_case("5000 x"))
    raises(ValueError, "Điểm mong đợi phải là số nguyên từ 0 đến 20000", lambda: parse_case("5000 20001"))
    cases = make_cases()
    amounts = {a for a, e in cases}
    assert add_case(cases, amounts, "500.000 100") == (500000, 100) and cases[-1] == (500000, 100) and 500000 in amounts
    raises(ValueError, "Số tiền đã có trong bảng: 500.000đ", lambda: add_case(cases, amounts, "500000 50"))
    raises(ValueError, "Số tiền đã có trong bảng: 0đ", lambda: add_case(cases, amounts, "0 1"))
    raises(ValueError, "Điểm mong đợi phải là số nguyên từ 0 đến 20000", lambda: add_case(cases, amounts, "700000 abc"))
    assert len(cases) == 6 and len(amounts) == 6, "dữ liệu sai thì không thêm"


def check_run():
    cases = make_cases() + [(500000, 100), (10000, 2)]
    copy = list(cases)
    r1 = run_table(points_v1, cases)
    assert r1[:6] == [(0, 0, 0, True), (9999, 0, 0, True), (10000, 1, 1, True), (250000, 25, 25, True), (499999, 49, 49, True), (500000, 100, 100, True)]
    assert r1[6] == (10000, 2, 1, False), "dòng test viết sai kết quả mong đợi thì không đạt ngay với bản đúng"
    assert summary(r1) == (6, 7, 10000)
    r2 = run_table(points_v2, cases)
    assert r2[0] == (0, 0, "lỗi ValueError", False), "hàm báo lỗi: ghi lại tên lỗi, không dừng chương trình"
    assert r2[1] == (9999, 0, 0, True), "sau dòng báo lỗi, các dòng sau vẫn chạy"
    assert r2[5] == (500000, 100, 50, False) and summary(r2) == (4, 7, 0)
    assert cases == copy and run_table(points_v1, []) == [] and summary([]) == (0, 0, None)
    assert summary(run_table(points_v2, make_cases()[1:])) == (4, 4, None), "bảng thiếu dòng biên thì bản lỗi vẫn đạt hết"
    assert run_table(lambda amount: 1 // (amount - 9999), [(9999, 0), (10000, 1)]) == [(9999, 0, "lỗi ZeroDivisionError", False), (10000, 1, 1, True)]


def check_big():
    cases = [(k * 1000, points_v1(k * 1000)) for k in range(100000)]
    amounts = set()
    table = []
    def task():
        for k in range(20000):
            add_case(table, amounts, "%d %d" % (k * 5000, k))
        return summary(run_table(points_v1, cases))
    assert run_limited(task, 2, "20.000 lần thêm và bảng 100.000 dòng phải xong trong 2 giây") == (100000, 100000, None)
    assert len(table) == 20000


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        'Có 5 dòng test',
        '1. 0đ | mong đợi 0 | thực tế lỗi ValueError | SAI',
        'Bản mới: 4/5 dòng đạt, dòng sai đầu tiên: 0đ',
        '1. 0đ | mong đợi 0 | thực tế 0 | ĐẠT',
        'Bản đang chạy: 5/5 dòng đạt',
        'Đã thêm dòng 6: 500.000đ -> 100 điểm',
        '1. 0đ | mong đợi 0 | thực tế lỗi ValueError | SAI',
        '6. 500.000đ | mong đợi 100 | thực tế 50 | SAI',
        'Bản mới: 4/6 dòng đạt, dòng sai đầu tiên: 0đ',
        'Lỗi: Số tiền đã có trong bảng: 500.000đ',
        'Lỗi: Số tiền đã có trong bảng: 10.000đ',
        '1. 0đ | mong đợi 0 | thực tế 0 | ĐẠT',
        '6. 500.000đ | mong đợi 100 | thực tế 100 | ĐẠT',
        'Bản đang chạy: 6/6 dòng đạt',
        'Lỗi: Dòng test gồm số tiền và điểm mong đợi',
        'Lỗi: Điểm mong đợi phải là số nguyên từ 0 đến 20000',
        'Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.',
        'Bảng có 6 dòng test. Tạm biệt!',
    ])


CHECKS = [
    ("Đọc dòng test và thêm vào bảng, chặn số tiền trùng", check_parse_add),
    ("Chạy bảng test: dòng sai, hàm báo lỗi, tổng kết", check_run),
    ("Bảng 100.000 dòng trong 2 giây", check_big),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '4',
    '3',
    '2',
    '500000 100',
    '4',
    '2',
    '500.000 50',
    '2',
    '10000 2',
    '3',
    '2',
    'abc',
    '2',
    '700000 x',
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
