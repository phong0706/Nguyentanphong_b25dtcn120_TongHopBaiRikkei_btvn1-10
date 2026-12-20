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
import xep_hang_cua_hang
from xep_hang_cua_hang import ALLOWED, SlowReport, Report, make_stores, make_fake_stores, benchmark


def codes(rows):
    return [r[0] for r in rows]


def outcome(task):
    try:
        return task()
    except ValueError as error:
        return str(error)


def check_sample():
    stores = make_stores()
    snapshot = [s[:] for s in stores]
    report = Report(stores)
    assert codes(report.rank("Doanh thu giảm,  hài lòng giảm")) == ["TG02", "TG04", "TG06", "TG03", "TG01", "TG05"]
    assert codes(report.rank("số đơn giảm")) == ["TG02", "TG04", "TG06", "TG01", "TG03", "TG05"]
    assert codes(report.rank("tỉnh tăng, doanh thu giảm")) == ["TG05", "TG06", "TG01", "TG02", "TG04", "TG03"]
    assert stores == snapshot, "xếp hạng không được sửa dữ liệu"
    rows = report.rank("hài lòng giảm")
    rows[0][2] = 0
    assert stores == snapshot, "kết quả phải là bản chép, sửa kết quả không đổi dữ liệu"
    for text, msg in (("doanh thu tăng", "Tiêu chí không hợp lệ: doanh thu tăng"), ("số đơn giảm, Số đơn giảm", "Tiêu chí bị lặp: số đơn giảm"),
                      (" , ", "Cần ít nhất một tiêu chí")):
        assert outcome(lambda: report.rank(text)) == msg
    assert codes(report.top("hài lòng giảm", " 2 ")) == ["TG03", "TG05"]
    assert outcome(lambda: report.top("x", "0")) == "Tiêu chí không hợp lệ: x"
    assert outcome(lambda: report.top("hài lòng giảm", "7")) == "Số cửa hàng phải từ 1 đến 6"
    assert report.update(" tg05 ", "2000", "800") == "TG05" and codes(report.top("doanh thu giảm", "1")) == ["TG05"]
    assert outcome(lambda: report.update("TG09", "x", "x")) == "Không có cửa hàng TG09"
    assert outcome(lambda: report.update("TG01", "100001", "x")) == "Doanh thu phải là số nguyên từ 0 đến 100000 (triệu đồng)"
    assert outcome(lambda: report.update("TG01", "5", "-1")) == "Số đơn phải là số nguyên từ 0 đến 100000"


def check_same_random():
    rng = random.Random(100)
    for _ in range(120):
        stores = make_fake_stores(rng, rng.randint(0, 15))
        for s in stores:
            s[2], s[3] = s[2] % 100, s[3] % 30  # nhiều cửa hàng bằng nhau
        slow, new = SlowReport([s[:] for s in stores]), Report([s[:] for s in stores])
        for _ in range(4):
            crit = ", ".join(rng.sample(ALLOWED, rng.randint(0, 3)) + rng.choice([[], ["x"]]))
            k = str(rng.randint(0, 16))
            assert outcome(lambda: slow.top(crit, k)) == outcome(lambda: new.top(crit, k)), crit
            code = "T%05d" % rng.randint(0, 16)
            vals = (str(rng.randint(0, 120)), rng.choice(["5", "-1", "100001"]))
            assert outcome(lambda: slow.update(code, *vals)) == outcome(lambda: new.update(code, *vals))


def check_fast():
    stores = make_fake_stores(random.Random(11), 50000)
    report = Report(stores)
    out = run_limited(lambda: report.rank("hài lòng giảm, tỉnh tăng, doanh thu giảm"), 3, "50.000 cửa hàng phải xếp xong trong 3 giây")
    assert codes(out) == codes(sorted(stores, key=lambda s: (-s[4], s[1], -s[2], s[0])))
    for name in ("rank", "top", "update"):
        src = body_of(getattr(Report, name))
        assert "SlowReport" not in src and ".sort(" not in src, name
    rows = benchmark((200, 400))
    assert len(rows) == 2 and rows[1][1] > rows[1][2]


def check_cli():
    out = run_cli(120)
    appear_in_order(out, [
        "1. TG02 | TP.HCM | 1250 triệu | 520 đơn | 4.4 điểm", "3. TG06 | Hà Nội | 960 triệu | 450 đơn | 4.5 điểm",
        "Lỗi: Tiêu chí không hợp lệ: doanh số giảm", "1. TG03 | Đà Nẵng | 820 triệu | 390 đơn | 4.8 điểm",
        "2. TG05 | Cần Thơ | 540 triệu | 300 đơn | 4.8 điểm", "Lỗi: Số cửa hàng phải từ 1 đến 6", "Đã cập nhật TG01",
        "Lỗi: Không có cửa hàng TG07", "1. TG01 | Hà Nội | 1300 triệu | 610 đơn | 4.6 điểm",
        "n | bản cũ (ms) | bản mới (ms)", "1000 |", "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", "Tạm biệt!",
    ])


CHECKS = [
    ("Bảng mẫu: ba bộ tiêu chí, bản chép, lỗi, top, cập nhật", check_sample),
    ("Cùng kết quả và lỗi với SlowReport trên 120 bảng ngẫu nhiên", check_same_random),
    ("Bản mới: 50.000 cửa hàng trong 3 giây; bảng đo", check_fast),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    'doanh thu giảm, hài lòng giảm',
    '1',
    'doanh số giảm',
    '2',
    'hài lòng giảm',
    '2',
    '2',
    'số đơn giảm',
    '9',
    '3',
    'tg01',
    '1300',
    '610',
    '3',
    'TG07',
    '1',
    '1',
    '1',
    'doanh thu giảm',
    '4',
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
