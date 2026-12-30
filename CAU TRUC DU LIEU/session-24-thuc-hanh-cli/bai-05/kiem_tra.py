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

from bang_do import make_rows, parse_measure, add_measure, ratios, average_ratio, guess, spread, predict


def near(a, b):
    return abs(a - b) < 1e-9 * max(1.0, abs(b))


def check_parse_add():
    assert parse_measure("16000 540.5") == (16000, 540.5) and parse_measure(" 500   0,25 ") == (500, 0.25) and parse_measure("1 3600000") == (1, 3600000.0)
    for bad in ("16000", "", "1 2 3"):
        raises(ValueError, "Số đo gồm kích thước và thời gian (ms)", lambda: parse_measure(bad))
    for bad in ("0 5", "-4 5", "1.5 5", "100000001 5"):
        raises(ValueError, "Kích thước phải là số nguyên từ 1 đến 100000000", lambda: parse_measure(bad))
    for bad in ("500 0", "500 -3", "500 nhanh", "500 3600000.5", "500 1,2,3", "500 nan"):
        raises(ValueError, "Thời gian phải là số lớn hơn 0 và không quá 3600000", lambda: parse_measure(bad))
    rows = make_rows()
    assert add_measure(rows, "16000 540,5") == (16000, 540.5) and rows[-1] == (16000, 540.5) and len(rows) == 5
    raises(ValueError, "Kích thước phải gấp đôi dòng trước: cần 32000", lambda: add_measure(rows, "30000 900"))
    raises(ValueError, "Kích thước phải gấp đôi dòng trước: cần 32000", lambda: add_measure(rows, "16000 900"))
    raises(ValueError, "Thời gian phải là số lớn hơn 0 và không quá 3600000", lambda: add_measure(rows, "32000 0"))
    assert len(rows) == 5, "dữ liệu sai thì không thêm"
    empty = []
    assert add_measure(empty, "777 1.5") == (777, 1.5) and add_measure(empty, "1554 3") == (1554, 3.0), "bảng trống nhận kích thước bất kỳ"


def check_ratio_guess():
    rows = make_rows()
    copy = list(rows)
    r = ratios(rows)
    assert len(r) == 3 and near(r[0], 8.3 / 2.1) and near(r[1], 33.5 / 8.3) and near(r[2], 133.0 / 33.5) and rows == copy
    assert ratios([]) == [] and ratios([(5, 1.0)]) == []
    assert near(average_ratio(rows), (8.3 / 2.1 + 33.5 / 8.3 + 133.0 / 33.5) / 3)
    assert near(spread(rows), 33.5 / 8.3 - 8.3 / 2.1) and near(spread([(1, 2.0), (2, 4.0), (4, 16.0)]), 2.0)
    for few in ([], [(5, 1.0)], [(5, 1.0), (10, 2.0)]):
        raises(ValueError, "Cần ít nhất 3 dòng số đo", lambda: average_ratio(few))
        raises(ValueError, "Cần ít nhất 3 dòng số đo", lambda: spread(few))
    assert [guess(x) for x in (0.9, 1.0, 1.49)] == ["O(1) hoặc O(log n)"] * 3
    assert [guess(x) for x in (1.5, 2.0, 2.2, 2.99)] == ["O(n) hoặc O(n log n)"] * 4
    assert [guess(x) for x in (3.0, 4.0, 5.99)] == ["O(n²)"] * 3 and [guess(x) for x in (6.0, 8.1, 20.0)] == ["O(n³) hoặc lớn hơn"] * 3


def check_predict():
    rows = make_rows()
    ratio = average_ratio(rows)
    size, doubles, ms = predict(rows, " 64000 ")
    assert (size, doubles) == (64000, 3) and near(ms, 133.0 * ratio ** 3)
    size, doubles, ms = predict(rows, "16000")
    assert (size, doubles) == (16000, 1) and near(ms, 133.0 * ratio)
    for bad in ("8000", "4000", "20000", "0", "abc", "-16000", "24000"):
        raises(ValueError, "Kích thước dự đoán phải bằng 8000 nhân 2, 4, 8, ...", lambda: predict(rows, bad))
    raises(ValueError, "Cần ít nhất 3 dòng số đo", lambda: predict(rows[:2], "8000"))
    linear = [(500, 1.0), (1000, 2.0), (2000, 4.0)]
    assert predict(linear, "2048000")[1:] == (10, 4096.0)
    assert len(rows) == 4


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        '4. n = 8000 | 133.0 ms | tỉ lệ 3.97',
        'Có 4 dòng số đo',
        'Tỉ lệ trung bình 3.99: O(n²)',
        'Dự đoán n = 64000: 8.4 giây (tỉ lệ trung bình 3.99, gấp đôi 3 lần)',
        'Đã thêm dòng 5: n = 16000, 540.5 ms',
        'Lỗi: Kích thước phải gấp đôi dòng trước: cần 32000',
        'Lỗi: Kích thước dự đoán phải bằng 16000 nhân 2, 4, 8, ...',
        'Đã xóa bảng số đo',
        'Lỗi: Cần ít nhất 3 dòng số đo',
        'Đã thêm dòng 1: n = 500, 0.9 ms',
        'Đã thêm dòng 2: n = 1000, 1.9 ms',
        'Đã thêm dòng 3: n = 2000, 3.7 ms',
        'Tỉ lệ trung bình 2.03: O(n) hoặc O(n log n)',
        'Đã thêm dòng 4: n = 4000, 14.0 ms',
        'Tỉ lệ trung bình 2.61: O(n) hoặc O(n log n)',
        'Cảnh báo: các tỉ lệ chênh nhau 1.84, nên đo lại',
        'Lỗi: Thời gian phải là số lớn hơn 0 và không quá 3600000',
        'Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.',
        'Bảng có 4 dòng số đo. Tạm biệt!',
    ])


CHECKS = [
    ("Đọc số đo, thêm dòng: dấu phẩy thập phân, kích thước phải gấp đôi", check_parse_add),
    ("Tỉ lệ, trung bình, độ chênh và kết luận ở các mốc 1.5, 3, 6", check_ratio_guess),
    ("Dự đoán thời gian theo số lần gấp đôi", check_predict),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '3',
    '4',
    '64000',
    '2',
    '16000 540,5',
    '2',
    '30000 900',
    '4',
    '20000',
    '5',
    '3',
    '2',
    '500 0,9',
    '2',
    '1000 1,9',
    '2',
    '2000 3,7',
    '3',
    '2',
    '4000 14',
    '3',
    '2',
    '8000 x',
    '7',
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
