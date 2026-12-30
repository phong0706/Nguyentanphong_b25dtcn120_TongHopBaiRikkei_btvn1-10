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
import san_luong
from san_luong import make_output, slow_total, slow_best, slow_report, parse_requests, build_prefix, fast_total, fast_best, fast_report, benchmark


def check_same():
    output = make_output()
    copy = list(output)
    prefix = build_prefix(output)
    assert prefix[0] == 0 and len(prefix) == 13 and prefix[-1] == sum(output)
    for a in range(1, 13):
        for b in range(a, 13):
            assert fast_total(prefix, a, b) == slow_total(output, a, b), (a, b)
    for k in range(1, 13):
        assert fast_best(prefix, k) == slow_best(output, k), "kỳ %d ngày" % k
    assert fast_best(build_prefix([7, 7, 7]), 1) == (1, 7), "bằng nhau chọn kỳ sớm nhất như bản cũ"
    assert fast_best(build_prefix([0, 0]), 2) == (1, 0), "sản lượng 0 vẫn là một kỳ hợp lệ"
    assert output == copy
    no_scan(fast_total, "sum(")
    rng = random.Random(22)
    for _ in range(200):
        out = [rng.randint(0, 9) for _ in range(rng.randint(1, 12))]
        reqs = []
        for _ in range(rng.randint(0, 8)):
            if rng.random() < 0.5:
                a, b = rng.randint(1, len(out)), rng.randint(1, len(out))
                reqs.append(("T", min(a, b), max(a, b)))
            else:
                reqs.append(("K", rng.randint(1, len(out))))
        assert fast_report(out, reqs) == slow_report(out, reqs), (out, reqs)


def check_parse():
    assert parse_requests(" t 3 7 ;K 4;; T 12 12", 12) == [("T", 3, 7), ("K", 4), ("T", 12, 12)]
    raises(ValueError, "Chưa nhập yêu cầu nào", lambda: parse_requests(" ; ", 12))
    for bad in ("T 7 3", "T 0 4", "T 3 13", "K 0", "K 13", "T 3", "K 2 5", "X 1 2", "T a 4", "K -2"):
        raises(ValueError, "Yêu cầu thứ 2 không hợp lệ: " + bad, lambda: parse_requests("K 1; " + bad, 12))


def check_fast():
    rng = random.Random(22)
    output = [rng.randint(0, 400) for _ in range(300000)]
    reqs = [("K", 100000)]
    for _ in range(100000):
        a, b = rng.randint(1, 300000), rng.randint(1, 300000)
        reqs.append(("T", min(a, b), max(a, b)))
    calls = []
    real = san_luong.build_prefix

    def counting(out):
        calls.append(1)
        return real(out)

    san_luong.build_prefix = counting
    try:
        res = run_limited(lambda: fast_report(output, reqs), 3, "300.000 ngày, 100.000 yêu cầu phải xong trong 3 giây")
    finally:
        san_luong.build_prefix = real
    assert len(calls) == 1, "fast_report phải dựng mảng cộng dồn đúng MỘT lần cho cả loạt (đang dựng %d lần)" % len(calls)
    assert res[1] == sum(output[reqs[1][1] - 1:reqs[1][2]]) and len(res) == 100001
    rows = benchmark((300, 600), 20)
    assert [r[0] for r in rows] == [300, 600] and all(len(r) == 3 and r[1] > 0 and r[2] > 0 for r in rows)


def check_cli():
    out = run_cli(120)
    lines = [
        'Có 12 ngày',
        'Ngày 6 đến 8: 1120 nghìn hộp',
        'Kỳ 3 ngày cao nhất: ngày 6 đến 8, 1120 nghìn hộp',
        'Ngày 4 đến 4: 0 nghìn hộp',
        'Đã chạy 3 yêu cầu',
        'Kỳ 12 ngày cao nhất: ngày 1 đến 12, 3580 nghìn hộp',
        'Ngày 1 đến 12: 3580 nghìn hộp',
        'Kỳ 1 ngày cao nhất: ngày 7 đến 7, 390 nghìn hộp',
        'Đã chạy 3 yêu cầu',
        'Lỗi: Yêu cầu thứ 2 không hợp lệ: T 9 2',
        'Lỗi: Yêu cầu thứ 1 không hợp lệ: K 13',
        'Lỗi: Chưa nhập yêu cầu nào',
        'Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.',
        'n | bản cũ (ms) | bản mới (ms)',
        'Tạm biệt!',
    ]
    appear_in_order(out, lines[:-1] + ["n=8000 |", lines[-1]])


CHECKS = [
    ("Bản mới cùng kết quả với bản cũ: tổng theo khoảng, kỳ cao nhất, loạt yêu cầu", check_same),
    ("Đọc loạt yêu cầu, báo đúng yêu cầu sai", check_parse),
    ("300.000 ngày, 100.000 yêu cầu trong 3 giây; dựng mảng cộng dồn một lần", check_fast),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    'T 6 8; K 3; t 4 4',
    '2',
    'K 12; T 1 12; K 1',
    '2',
    'T 3 7; T 9 2',
    '2',
    'K 13',
    '2',
    ';',
    '7',
    '3',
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
