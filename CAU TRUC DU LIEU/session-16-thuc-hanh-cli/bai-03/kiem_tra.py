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

import suat_chieu
from suat_chieu import make_shows, check_time, add_show, sort_shows, book


def check_time_add_book():
    s = make_shows()
    assert check_time(" 08:00 ") == "08:00" and check_time("23:59") == "23:59"
    for bad in ("07:59", "24:00", "9:15", "09:60", "09-15", "ab:cd", ""):
        raises(ValueError, "Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59", lambda: check_time(bad))
    assert add_show(s, "s6", " Thám tử Kiên ", "16:20", "80") == "S6" and s[-1] == ["S6", "Thám tử Kiên", "16:20", 80]
    raises(ValueError, "Mã suất trống hoặc đã có: S1", lambda: add_show(s, "s1", "X", "10:00", "5"))
    raises(ValueError, "Số ghế phải là số nguyên từ 0 đến 200", lambda: add_show(s, "S7", "X", "10:00", "201"))
    assert book(s, "s3", "5") == 0
    raises(ValueError, "Suất S3 chỉ còn 0 ghế", lambda: book(s, "S3", "1"))
    for bad in ("0", "11", "x"):
        raises(ValueError, "Số vé phải từ 1 đến 10", lambda: book(s, "S1", bad))
    raises(ValueError, "Không có suất S9", lambda: book(s, "s9", "1"))


def check_sort_modes():
    s = make_shows()
    rows, _ = sort_shows(s, "gio")
    assert [r[0] for r in rows] == ["S2", "S4", "S3", "S1", "S5"]
    rows, _ = sort_shows(s, "ghe")
    assert [r[0] for r in rows] == ["S2", "S1", "S5", "S3", "S4"]
    assert [r[0] for r in s] == ["S1", "S2", "S3", "S4", "S5"], "không được sửa lịch gốc"
    no_builtin_sort(suat_chieu)


def check_passes():
    s = make_shows()
    rows, _ = sort_shows(s, "gio")
    assert sort_shows(rows, "gio")[1] == 1, "lịch đã xếp chỉ cần 1 lượt"
    near = rows[:]
    near[1], near[2] = near[2], near[1]
    assert sort_shows(near, "gio")[1] == 2
    assert sort_shows([], "ghe") == ([], 0)


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        "S2 | 09:15 | Lật Mặt 8 | 120 ghế trống", "S4 | 10:45 | Hoạt hình Tí Hon | Hết vé", "(xếp xong sau 3 lượt)",
        "S1 | 19:30 | Mắt Biếc 2 | 42 ghế trống", "S5 | 21:50 | Lật Mặt 8 | 42 ghế trống",
        "Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.", "Đã thêm suất S6",
        "Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59", "Đặt vé thành công. Còn 0 ghế",
        "Lỗi: Suất S3 chỉ còn 0 ghế", "Lỗi: Số vé phải từ 1 đến 10", "Lỗi: Không có suất S9",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.", "Tạm biệt!",
    ])


CHECKS = [
    ("Giờ chiếu, thêm suất, đặt vé", check_time_add_book),
    ("Xếp theo giờ và theo ghế trống trên bản chép", check_sort_modes),
    ("Cờ dừng sớm: số lượt", check_passes),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '1',
    '1',
    '2',
    '1',
    '3',
    '2',
    's6',
    'Thám tử Kiên',
    '16:20',
    '80',
    '2',
    'S7',
    'Phim đêm',
    '7:30',
    '10',
    '3',
    's3',
    '5',
    '3',
    'S3',
    '1',
    '3',
    'S1',
    '12',
    '3',
    'S9',
    '2',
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
