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
import sao_ke
from sao_ke import Statement, make_rows, period_scan, fake_rows, benchmark


def codes(rows):
    return [r[1] for r in rows]


def check_period():
    b = Statement(make_rows())
    assert codes(b.period("2026-12-01", "2026-12-05")) == ["GD000%d" % k for k in range(1, 7)], "gồm cả hai đầu khoảng"
    assert codes(b.period("2026-12-05", "2026-12-05")) == ["GD0004", "GD0005", "GD0006"]
    assert b.period("2026-12-06", "2026-12-07") == [] and b.period("2026-11-01", "2026-11-30") == []
    assert len(b.period("2026-01-01", "2026-12-31")) == 8
    assert b.summary("2026-12-03", "2026-12-08") == (5, 2000000, -6334000)
    assert b.summary("2026-12-06", "2026-12-07") == (0, 0, 0)
    raises(ValueError, "Khoảng ngày không hợp lệ: 2026-12-08 - 2026-12-01", lambda: b.period("2026-12-08", "2026-12-01"))
    for bad in ("2026-13-01", "2026/12/01", "26-12-01", "", "2026-12-1"):
        raises(ValueError, "Ngày phải có dạng YYYY-MM-DD", lambda: b.period(bad, "2026-12-31"))
    assert Statement().period("2026-01-01", "2026-12-31") == []
    src = body_of(Statement.bounds)
    assert "for " not in src and "while " not in src, "bounds phải dùng bisect, không vòng lặp"


def check_add():
    b = Statement(make_rows())
    assert b.add("2026-12-05", "-120000", " Ăn trưa ") == ("GD0009", 6)
    assert b.add("2026-11-30", "+500000", "Hoàn tiền") == ("GD0010", 0)
    assert b.add("2026-12-31", "1000", "Lãi") == ("GD0011", 10)
    assert b.dates == [r[0] for r in b.rows] and b.dates == sorted(b.dates), "dates phải khớp rows và luôn xếp"
    assert codes(b.period("2026-12-05", "2026-12-05")) == ["GD0004", "GD0005", "GD0006", "GD0009"]
    for bad in ("0", "abc", "1.5", "600000000", "", "--5"):
        raises(ValueError, "Số tiền phải là số nguyên khác 0, từ -500000000 đến 500000000", lambda: b.add("2026-12-05", bad, "x"))
    raises(ValueError, "Nội dung phải có từ 1 đến 30 ký tự", lambda: b.add("2026-12-05", "5", "  "))
    raises(ValueError, "Ngày phải có dạng YYYY-MM-DD", lambda: b.add("2026-12-32", "5", "x"))
    assert len(b.rows) == 11 and b.next_no == 12, "lỗi thì không thêm, không tăng số mã"


def check_big_bench():
    rng = random.Random(5)
    rows = fake_rows(rng, 200000)
    b = Statement(rows)
    pairs = []
    for _ in range(20000):
        x, y = "2026-%02d-%02d" % (rng.randint(1, 12), rng.randint(1, 28)), "2026-%02d-%02d" % (rng.randint(1, 12), rng.randint(1, 28))
        pairs.append((min(x, y), max(x, y)))
    res = run_limited(lambda: [b.bounds(x, y) for x, y in pairs], 2, "20.000 lần tra trên 200.000 giao dịch phải xong trong 2 giây")
    for (x, y), (i, j) in list(zip(pairs, res))[:20]:
        assert j - i == len(period_scan(rows, x, y))
    table = benchmark((5000, 20000), 50)
    assert len(table) == 2 and table[1][1] > table[1][2] * 5, "bảng đo: bisect phải nhanh hơn rõ rệt ở n lớn"


def check_cli():
    out = run_cli(120)
    appear_in_order(out, [
        "2026-12-01 | GD0001 | 15.000.000đ | Nhận lương", "2026-12-10 | GD0008 | -150.000đ | Nạp điện thoại",
        "Đã thêm GD0009 ở vị trí 6", "Lỗi: Số tiền phải là số nguyên khác 0, từ -500000000 đến 500000000",
        "2026-12-05 | GD0009 | -120.000đ | Ăn trưa", "Có 4 giao dịch | tiền vào 2.000.000đ | tiền ra -254.000đ",
        "Có 0 giao dịch | tiền vào 0đ | tiền ra 0đ", "Lỗi: Khoảng ngày không hợp lệ: 2026-12-08 - 2026-12-01",
        "Lỗi: Ngày phải có dạng YYYY-MM-DD", "n | duyệt cả sổ (ms) | bisect (ms)", "80000 |",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", "Sổ có 9 giao dịch. Tạm biệt!",
    ])


CHECKS = [
    ("Tra khoảng ngày: hai đầu, ngày trùng, khoảng rỗng, ngược, sổ rỗng; bisect", check_period),
    ("Thêm giao dịch đúng chỗ, dates khớp rows, thông báo lỗi", check_add),
    ("20.000 lần tra trên 200.000 giao dịch; bảng đo", check_big_bench),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    '2026-12-05',
    '-120000',
    'Ăn trưa',
    '2',
    '2026-12-05',
    '1.5',
    'Lỗi',
    '3',
    '2026-12-05',
    '2026-12-05',
    '3',
    '2026-12-06',
    '2026-12-07',
    '3',
    '2026-12-08',
    '2026-12-01',
    '3',
    '2026/12/01',
    '2026-12-31',
    '4',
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
