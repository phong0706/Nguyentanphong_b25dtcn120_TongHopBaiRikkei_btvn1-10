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
import suat_chieu
from suat_chieu import make_shows, check_criterion, sort_shows, book, still_open


def codes(rows):
    return [r[0] for r in rows]


def check_sort():
    shows = make_shows()
    snapshot = [s[:] for s in shows]
    assert codes(sort_shows(shows, " 1 ")) == ["S02", "S03", "S05", "S06", "S01", "S04"]
    assert codes(sort_shows(shows, "2")) == ["S02", "S05", "S03", "S06", "S01", "S04"]
    assert codes(sort_shows(shows, "3")) == ["S02", "S05", "S03", "S01", "S06", "S04"]
    assert shows == snapshot, "không được sửa lịch gốc"
    for bad in ("0", "4", "", "giờ"):
        raises(ValueError, "Tiêu chí phải là 1, 2 hoặc 3", lambda: sort_shows(shows, bad))
    src = body_of(sort_shows)
    assert "sorted(" in src and "key=" in src, "dùng sorted với tham số key"
    assert "reverse" not in src, "không dùng reverse: chỉ đổi dấu phần cần giảm dần"
    assert ".sort(" not in src


def check_book():
    shows = make_shows()
    assert book(shows, " s02 ", "20") == ("S02", 100)
    raises(ValueError, "Suất S04 đã hết vé", lambda: book(shows, "S04", "1"))
    raises(ValueError, "Không có suất S09", lambda: book(shows, "s09", "1"))
    for bad in ("0", "43", "-1", "2.5", ""):
        raises(ValueError, "Số vé phải từ 1 đến 42", lambda: book(shows, "S01", bad))
    assert book(shows, "S06", "42") == ("S06", 0)
    assert codes(still_open(shows)) == ["S02", "S03", "S05", "S01"]
    assert codes(sort_shows(shows, "2")) == ["S02", "S05", "S03", "S01", "S06", "S04"]


def check_big():
    rng = random.Random(3)
    big = [["X%05d" % k, rng.choice(["A", "B", "C"]), "%02d:%02d" % (rng.randint(8, 23), rng.choice([0, 15, 30, 45])),
            rng.randint(1, 9), rng.randint(0, 150)] for k in range(20000)]
    for c, key in (("1", lambda s: (s[2], s[3])), ("2", lambda s: (-s[4], s[2], s[3])), ("3", lambda s: (s[1], s[2]))):
        out = run_limited(lambda: sort_shows(big, c), 2, "20.000 suất phải xếp xong trong 2 giây")
        assert codes(out) == codes(sorted(big, key=key)), "tiêu chí " + c


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        "1. S02 | 09:15 | P1 | Doraemon | 120 ghế", "5. S01 | 19:30 | P3 | Lật Mặt 8 | 42 ghế",
        "3. S03 | 09:15 | P2 | Lật Mặt 8 | 42 ghế", "Lỗi: Tiêu chí phải là 1, 2 hoặc 3",
        "Đã đặt vé suất S05, còn 0 ghế", "Lỗi: Suất S04 đã hết vé", "Lỗi: Số vé phải từ 1 đến 42",
        "Lỗi: Không có suất S10", "4. S01 | 19:30 | P3 | Lật Mặt 8 | 42 ghế",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.", "Tạm biệt!",
    ])


CHECKS = [
    ("Ba tiêu chí xếp bằng sorted và khóa tuple, không sửa lịch", check_sort),
    ("Đặt vé, hết vé, số vé sai, suất còn vé", check_book),
    ("20.000 suất, ba tiêu chí", check_big),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '1',
    '1',
    '2',
    '1',
    '5',
    '2',
    'S05',
    '80',
    '2',
    's04',
    '1',
    '2',
    'S01',
    '50',
    '2',
    'S10',
    '1',
    '3',
    '0',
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
