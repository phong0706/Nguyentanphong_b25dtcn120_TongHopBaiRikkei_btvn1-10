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
import kho_pho_mai
from kho_pho_mai import SlowPantry, Pantry, make_rows, fake_rows, benchmark


def outcome(task):
    try:
        return ("ok", task())
    except ValueError as error:
        return ("lỗi", str(error))


def check_sample():
    p = Pantry(make_rows())
    assert p.listing() == SlowPantry(make_rows()).listing() and p.total() == 79
    assert p.count_until("2027-01-05") == 3 and p.count_until("2027-01-02") == 0
    assert p.take("2027-01-04", "12") == [("LO100001", 12)], "lô hết hạn hôm qua phải bị bỏ trước khi xuất"
    assert p.total() == 59 and p.listing()[0] == ("2027-01-05", "LO100001", 8)
    assert p.take("2027-01-05", "30") == [("LO100001", 8), ("LO100004", 6), ("LO100003", 15), ("LO100005", 1)], "đúng ngày hạn vẫn dùng được"
    assert p.listing() == [("2027-01-12", "LO100005", 29)] and p.total() == 29
    raises(ValueError, "Chỉ còn 0 phần dùng được", lambda: p.take("2027-01-13", "1"))
    assert p.listing() == [] and p.total() == 0, "báo lỗi thiếu hàng nhưng lô hết hạn vẫn đã bị bỏ, như bản cũ"
    assert p.add("lo100009", "2027-02-01", "10") == "LO100009"
    raises(ValueError, "Mã lô đã có: LO100009", lambda: p.add("LO100009", "2027-13-01", "0"))
    raises(ValueError, "Số phần phải là số nguyên từ 1 đến 1000", lambda: p.add("LO100010", "2027-02-01", "1001"))
    assert Pantry().expire("2027-01-01") == 0


def check_same_random():
    rng = random.Random(10)
    for _ in range(80):
        rows = fake_rows(rng, rng.randint(0, 10))
        old, new = SlowPantry(rows), Pantry(rows)
        for _ in range(40):
            k = rng.randrange(4)
            day = "2027-%02d-%02d" % (rng.randint(1, 12), rng.choice((1, 10, 20, 28, 40)))
            qty = str(rng.choice((0, 1, 5, 20, 60, 1001)))
            lot = rng.choice(("LO%06d" % rng.randrange(14), "LX01", "lo%06d" % rng.randrange(10)))
            if k == 0:
                a, b = outcome(lambda: old.add(lot, day, qty)), outcome(lambda: new.add(lot, day, qty))
            elif k == 1:
                a, b = outcome(lambda: old.take(day, qty)), outcome(lambda: new.take(day, qty))
            elif k == 2:
                a, b = outcome(lambda: old.expire(day)), outcome(lambda: new.expire(day))
            else:
                a, b = outcome(lambda: old.count_until(day)), outcome(lambda: new.count_until(day))
            assert a == b, f"khác bản cũ: {a} và {b}"
            assert old.listing() == new.listing() and old.total() == new.total()


def check_rules():
    for name in ("add", "count_until", "total"):
        src = body_of(getattr(Pantry, name))
        assert "for " not in src and "while " not in src and "sum(" not in src, f"Pantry.{name} không được duyệt kho"
    assert "sum(" not in body_of(Pantry.take), "take không được cộng lại cả kho"
    for name in ("add", "expire", "take", "count_until", "total", "listing"):
        assert "SlowPantry" not in body_of(getattr(Pantry, name)), "bản mới không được gọi bản cũ"


def check_fast():
    rng = random.Random(11)
    rows = fake_rows(rng, 200000)

    def run():
        p = Pantry(rows)
        for k in range(20000):
            p.add("LO9%05d" % k, "2027-%02d-%02d" % (rng.randint(2, 12), rng.randint(1, 28)), "5")
            p.take("2027-01-01", "3")
            p.count_until("2027-%02d-15" % rng.randint(1, 12))
        return p
    p = run_limited(run, 3, "200.000 lô, 20.000 lượt phải xong trong 3 giây")
    assert p.total() == sum(q for _, _, q in p.listing())
    table = benchmark((1000, 2000), 100)
    assert table[1][1] > table[1][2]


def check_cli():
    out = run_cli(120)
    appear_in_order(out, [
        "2027-01-03 | LO100002 | 8 phần", "Tổng 79 phần", "LO100001: 12 phần", "Đã xuất 12 phần từ 1 lô",
        "LO100004: 6 phần", "LO100003: 15 phần", "Đã xuất 30 phần từ 4 lô", "Lỗi: Chỉ còn 29 phần dùng được",
        "Có 1 lô hết hạn đến 2027-01-12", "Đã nhập LO100009", "Lỗi: Mã lô đã có: LO100009",
        "Lỗi: Số phần phải là số nguyên từ 1 đến 1000", "Đã bỏ 1 lô hết hạn", "Lỗi: Ngày phải có dạng YYYY-MM-DD",
        "n | bản cũ (ms) | bản mới (ms)", "8000 |", "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 7.", "Tạm biệt!",
    ])


CHECKS = [
    ("Bản mới trên dữ liệu mẫu: hết hạn, đúng ngày hạn, thiếu hàng, nhập lô", check_sample),
    ("Bản mới cùng kết quả và cùng lỗi với bản cũ trên 80 chuỗi thao tác ngẫu nhiên", check_same_random),
    ("Bản mới không duyệt cả kho, không gọi bản cũ", check_rules),
    ("200.000 lô, 20.000 lượt trong 3 giây; bảng đo", check_fast),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '3',
    '2027-01-04',
    '12',
    '3',
    '2027-01-05',
    '30',
    '3',
    '2027-01-05',
    '40',
    '5',
    '2027-01-12',
    '2',
    'lo100009',
    '2027-02-01',
    '10',
    '2',
    'LO100009',
    '2027-02-03',
    '5',
    '2',
    'LO100010',
    '2027-02-03',
    '1001',
    '4',
    '2027-01-20',
    '4',
    '2027/01/20',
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
