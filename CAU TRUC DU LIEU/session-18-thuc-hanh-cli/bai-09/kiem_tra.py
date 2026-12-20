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
import so_giao_dich
from so_giao_dich import SlowBook, Book, make_rows, benchmark


def outcome(book, text):
    try:
        return book.add_batch(text)
    except ValueError as error:
        return str(error)


def check_sample():
    book, slow = Book(make_rows()), SlowBook(make_rows())
    lot = "qr1010 08:01:00 50000; QR1004 08:00:05 70000;  ; QR1006 08:09:30 1000"
    assert outcome(book, lot) == outcome(slow, lot) == 3
    want = ["QR1003", "QR1004", "QR1007", "QR1010", "QR1001", "QR1002", "QR1005", "QR1006"]
    assert [r[1] for r in book.snapshot()] == want == [r[1] for r in slow.snapshot()]
    for bad, msg in (("QR2000 08:00:00 5000; QR1001 09:00:00 5000", "Giao dịch thứ 2: mã đã có: QR1001"),
                     ("QR2000 08:00:00 5000; QR2000 09:00:00 5000", "Giao dịch thứ 2: mã đã có: QR2000"),
                     ("QR2000 8:00:00 5000", "Giao dịch thứ 1: giờ phải có dạng HH:MM:SS"),
                     ("QR2000 08:00:00", "Giao dịch thứ 1: phải gồm mã, giờ và số tiền"),
                     (" ; ", "Lô không có giao dịch nào")):
        assert outcome(book, bad) == msg, bad
    assert len(book.snapshot()) == 8, "lô hỏng không được thêm giao dịch nào"
    assert [r[1] for r in book.between("08:00:05", "08:02:40")] == ["QR1003", "QR1004", "QR1007", "QR1010", "QR1001"]
    raises(ValueError, "Giờ bắt đầu không được muộn hơn giờ kết thúc", lambda: book.between("09:00:00", "08:00:00"))
    assert Book().snapshot() == [] and Book().add_batch("QR0001 00:00:00 1000") == 1


def check_same_random():
    rng = random.Random(90)
    for _ in range(100):
        book, slow = Book(), SlowBook()
        for _ in range(rng.randint(1, 6)):
            parts = []
            for _ in range(rng.randint(0, 6)):
                parts.append("QR%04d %02d:%02d:%02d %d" % (rng.randint(0, 30), rng.randint(8, 9), rng.randint(0, 2),
                                                          rng.choice([0, 5, 61]), rng.choice([500, 1000, 70000])))
            text = "; ".join(parts)
            assert outcome(book, text) == outcome(slow, text), text
        assert book.snapshot() == slow.snapshot()
        assert book.between("08:01:00", "09:01:59") == slow.between("08:01:00", "09:01:59")


def check_fast():
    rng = random.Random(91)
    def fill():
        book = Book()
        for b in range(40):
            book.add_batch("; ".join("QR%04d %02d:%02d:%02d 5000" % (b * 200 + k, rng.randint(8, 21), rng.randint(0, 59), rng.randint(0, 59))
                                     for k in range(200)))
        return book
    book = run_limited(fill, 3, "40 lô x 200 giao dịch phải xong trong 3 giây")
    rows = book.snapshot()
    assert len(rows) == 8000 and all((rows[k][0], rows[k][1]) <= (rows[k + 1][0], rows[k + 1][1]) for k in range(len(rows) - 1))
    for name in ("add_batch", "between", "snapshot"):
        src = body_of(getattr(Book, name))
        assert "sorted(" not in src and ".sort(" not in src and "SlowBook" not in src, name
    rows = benchmark((300, 600))
    assert len(rows) == 2 and rows[1][1] > rows[1][2]


def check_cli():
    out = run_cli(120)
    appear_in_order(out, [
        "1. 08:00:05 | QR1003 | 150000 đ", "Tổng 5 giao dịch, 1804000 đ", "Đã nhận 2 giao dịch",
        "Lỗi: Giao dịch thứ 2: mã đã có: QR1003", "Lỗi: Giao dịch thứ 1: số tiền phải là số nguyên từ 1000 đến 500000000",
        "Lỗi: Lô không có giao dịch nào", "2. 08:00:05 | QR1004 | 70000 đ", "Tổng 7 giao dịch, 1924000 đ",
        "1. 08:00:05 | QR1003 | 150000 đ", "Không có giao dịch trong khung giờ này",
        "Lỗi: Giờ bắt đầu không được muộn hơn giờ kết thúc", "n | bản cũ (ms) | bản mới (ms)", "2000 |",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", "Tạm biệt!",
    ])


CHECKS = [
    ("Lô mẫu: thứ tự, lỗi của lô, khung giờ", check_sample),
    ("Cùng kết quả và lỗi với SlowBook trên 100 chuỗi lô ngẫu nhiên", check_same_random),
    ("Bản mới: 40 lô x 200 giao dịch trong 3 giây; bảng đo", check_fast),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    'qr1010 08:01:00 50000; QR1004 08:00:05 70000',
    '2',
    'QR1011 10:00:00 5000; QR1003 10:00:01 5000',
    '2',
    'QR1012 10:00:00 500',
    '2',
    ' ;',
    '1',
    '3',
    '08:00:00',
    '08:00:59',
    '3',
    '12:00:00',
    '13:00:00',
    '3',
    '09:00:00',
    '08:00:00',
    '4',
    '6',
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
