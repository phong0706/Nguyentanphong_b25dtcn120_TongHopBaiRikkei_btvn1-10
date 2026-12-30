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
import so_tour
from so_tour import SlowTourBook, TourBook, make_rows, fake_rows, benchmark


def outcome(task):
    try:
        return ("ok", task())
    except ValueError as error:
        return ("lỗi", str(error))


def check_sample():
    b = TourBook(make_rows())
    assert b.listing() == SlowTourBook(make_rows()).listing()
    assert b.listing()[:2] == [("2027-01-05", "VT0001", 0), ("2027-01-05", "VT0003", 12)]
    assert b.next_tour("2027-01-05", "1") == ("2027-01-05", "VT0003", 12), "tour hết chỗ phải bị bỏ qua"
    assert b.next_tour("2027-01-06", "5") == ("2027-01-19", "VT0002", 20)
    assert b.next_tour("2027-02-03", "1") is None and b.next_tour("2027-01-01", "31") is None
    assert b.count_between("2027-01-05", "2027-01-19") == 4 and b.count_between("2027-01-06", "2027-01-11") == 0
    assert b.book("vt0004", "4") == 0
    raises(ValueError, "Tour VT0004 chỉ còn 0 chỗ", lambda: b.book("VT0004", "1"))
    raises(ValueError, "Không có tour: VT0009", lambda: b.book("VT0009", "1"))
    raises(ValueError, "Khoảng ngày không hợp lệ: 2027-02-01 - 2027-01-01", lambda: b.count_between("2027-02-01", "2027-01-01"))
    assert b.add("2027-01-12", "vt0007", "15") == "VT0007"
    raises(ValueError, "Mã tour đã có: VT0007", lambda: b.add("2027-13-01", "VT0007", "99"))
    raises(ValueError, "Số chỗ phải là số nguyên từ 1 đến 60", lambda: b.add("2027-01-01", "VT0008", "0"))
    assert TourBook().listing() == [] and TourBook().next_tour("2027-01-01", "1") is None


def check_same_random():
    rng = random.Random(99)
    for _ in range(60):
        rows = fake_rows(rng, rng.randint(0, 12))
        old, new = SlowTourBook(rows), TourBook(rows)
        for _ in range(40):
            k = rng.randrange(4)
            day = "2027-%02d-%02d" % (rng.randint(1, 12), rng.choice((1, 15, 28, 31, 40)))
            other = "2027-%02d-%02d" % (rng.randint(1, 12), rng.randint(1, 28))
            code = rng.choice(("VT%04d" % rng.randrange(15), "VX12", "vt0003"))
            seats = str(rng.choice((0, 1, 3, 10, 61, 40)))
            if k == 0:
                a, b = outcome(lambda: old.add(day, code, seats)), outcome(lambda: new.add(day, code, seats))
            elif k == 1:
                a, b = outcome(lambda: old.book(code, seats)), outcome(lambda: new.book(code, seats))
            elif k == 2:
                a, b = outcome(lambda: old.next_tour(day, seats)), outcome(lambda: new.next_tour(day, seats))
            else:
                a, b = outcome(lambda: old.count_between(day, other)), outcome(lambda: new.count_between(day, other))
            assert a == b, f"khác bản cũ: {a} và {b}"
        assert old.listing() == new.listing()


def check_rules():
    for name in ("add", "book", "count_between"):
        src = body_of(getattr(TourBook, name))
        assert "for " not in src and "while " not in src, f"TourBook.{name} không được duyệt danh sách"
    src = body_of(TourBook.next_tour)
    assert "bisect" in src, "next_tour phải nhảy tới ngày cần tìm bằng tìm kiếm nhị phân"
    for name in ("add", "book", "next_tour", "count_between", "listing"):
        assert "SlowTourBook" not in body_of(getattr(TourBook, name)), "bản mới không được gọi bản cũ"


def check_fast():
    rng = random.Random(9)
    rows = fake_rows(rng, 200000)

    def run():
        b = TourBook(rows)
        for k in range(20000):
            d = "2027-%02d-%02d" % (rng.randint(1, 12), rng.randint(1, 28))
            b.count_between(d, "2027-12-31")
            b.next_tour(d, "5")
            b.book("VT%04d" % (k % 9000), "1") if b.seats["VT%04d" % (k % 9000)] else None
        return b
    run_limited(run, 3, "200.000 tour, 20.000 lượt phải xong trong 3 giây")
    rows = benchmark((1000, 2000), 100)
    assert rows[1][1] > rows[1][2]


def check_cli():
    out = run_cli(120)
    appear_in_order(out, [
        "2027-01-05 | VT0001 | còn 0 chỗ", "2027-02-02 | VT0006 | còn 30 chỗ",
        "Tour gần nhất: VT0003 ngày 2027-01-05 (còn 12 chỗ)", "Không có tour phù hợp",
        "Đặt xong, tour còn 8 chỗ", "Lỗi: Tour VT0005 chỉ còn 2 chỗ", "Lỗi: Không có tour: VT0009",
        "Có 4 tour", "Lỗi: Khoảng ngày không hợp lệ: 2027-02-01 - 2027-01-01",
        "Đã thêm VT0007", "Lỗi: Mã tour đã có: VT0007", "Lỗi: Số chỗ phải là số nguyên từ 1 đến 60",
        "n | bản cũ (ms) | bản mới (ms)", "10000 |", "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 7.", "Tạm biệt!",
    ])


CHECKS = [
    ("Bản mới trên dữ liệu mẫu: tour hết chỗ, không có tour, đếm, đặt chỗ, thêm", check_sample),
    ("Bản mới cùng kết quả và cùng lỗi với bản cũ trên 60 chuỗi thao tác ngẫu nhiên", check_same_random),
    ("Bản mới không duyệt danh sách, tìm bằng nhị phân, không gọi bản cũ", check_rules),
    ("200.000 tour, 20.000 lượt trong 3 giây; bảng đo", check_fast),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '4',
    '2027-01-05',
    '1',
    '4',
    '2027-01-28',
    '31',
    '3',
    'vt0003',
    '4',
    '3',
    'VT0005',
    '3',
    '3',
    'VT0009',
    '1',
    '5',
    '2027-01-05',
    '2027-01-19',
    '5',
    '2027-02-01',
    '2027-01-01',
    '2',
    '2027-01-12',
    'vt0007',
    '15',
    '2',
    '2027-03-01',
    'VT0007',
    '10',
    '2',
    '2027-03-01',
    'VT0008',
    '0',
    '6',
    '9',
    '7',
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
