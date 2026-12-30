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
from dien_nang import make_usage, build_prefix, usage_between, compare_previous, peak_period, periods_over


def check_range_compare():
    usage = make_usage()
    copy = list(usage)
    prefix = build_prefix(usage)
    assert prefix[0] == 0 and len(prefix) == 21 and prefix[-1] == sum(usage) and usage == copy
    for a in range(1, 21):
        for b in range(a, 21):
            assert usage_between(prefix, a, b) == sum(usage[a - 1:b])
    raises(ValueError, "Khoảng ngày không hợp lệ: 8 - 2", lambda: usage_between(prefix, 8, 2))
    no_scan(usage_between, "sum(")
    assert compare_previous(prefix, 11, 13) == (58, 27, 31), "kỳ 11-13 so với kỳ 8-10"
    assert compare_previous(prefix, 4, 6) == (41, 24, 17), "kỳ trước là ngày 1-3: vừa đủ"
    assert compare_previous(prefix, 3, 5) == (36, None, None), "kỳ trước cần ngày 0: không đủ"
    assert compare_previous(prefix, 11, 20) == (sum(usage[10:]), sum(usage[:10]), sum(usage[10:]) - sum(usage[:10]))
    assert compare_previous(prefix, 1, 1) == (8, None, None) and compare_previous(prefix, 2, 2) == (7, 8, -1)
    raises(ValueError, "Khoảng ngày không hợp lệ: 5 - 4", lambda: compare_previous(prefix, 5, 4))
    src = body_of(compare_previous)
    assert "for " not in src and "sum(" not in src, "compare_previous chỉ dùng phép trừ trên prefix"


def check_peak_over():
    usage = make_usage()
    prefix = build_prefix(usage)
    for k in range(1, 21):
        sums = [sum(usage[s:s + k]) for s in range(20 - k + 1)]
        assert peak_period(prefix, k) == (sums.index(max(sums)) + 1, max(sums)), "kỳ %d ngày" % k
    assert peak_period(build_prefix([5, 9, 9, 5]), 1) == (2, 9), "bằng nhau chọn kỳ sớm nhất"
    assert peak_period(prefix, 0) is None and peak_period(prefix, 21) is None and peak_period([0], 1) is None
    assert periods_over(prefix, 3, 50) == [11, 18], "tổng phải LỚN HƠN ngưỡng (kỳ bắt đầu ngày 10 và ngày 12 có tổng đúng 50)"
    assert periods_over(prefix, 3, 58) == [] and periods_over(prefix, 3, 57) == [11]
    assert periods_over(prefix, 20, 0) == [1] and periods_over(prefix, 21, 0) == [] and periods_over(prefix, 0, 0) == []
    rng = random.Random(22)
    for _ in range(200):
        u = [rng.randint(0, 9) for _ in range(rng.randint(0, 10))]
        k, limit = rng.randint(-1, 11), rng.randint(0, 30)
        p = build_prefix(u)
        want = [s + 1 for s in range(len(u) - k + 1) if sum(u[s:s + k]) > limit] if 0 < k <= len(u) else []
        assert periods_over(p, k, limit) == want, (u, k, limit)


def check_big():
    rng = random.Random(22)
    usage = [rng.randint(0, 60) for _ in range(300000)]
    prefix = build_prefix(usage)
    got = run_limited(lambda: peak_period(prefix, 100000), 2, "300.000 ngày, kỳ 100.000 ngày phải xong trong 2 giây: mỗi kỳ một phép trừ")
    assert got[1] == max(prefix[s + 100000] - prefix[s] for s in range(200001))
    n_over = run_limited(lambda: len(periods_over(prefix, 100000, 0)), 2, "quá 2 giây")
    assert n_over == 200001


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        'Có 20 ngày, tổng 246 kWh',
        'Ngày 11 đến 13: 58 kWh',
        'Ngày 11 đến 13: 58 kWh, kỳ trước 27 kWh, chênh +31 kWh',
        'Ngày 3 đến 5: 36 kWh, chưa đủ dữ liệu kỳ trước',
        'Lỗi: Khoảng ngày không hợp lệ: 8 - 2',
        'Kỳ 3 ngày dùng nhiều nhất: ngày 11 đến 13, 58 kWh',
        'Kỳ 20 ngày dùng nhiều nhất: ngày 1 đến 20, 246 kWh',
        'Có 2 kỳ 3 ngày vượt 50 kWh, bắt đầu từ ngày: 11, 18',
        'Không có kỳ 3 ngày nào vượt 58 kWh',
        'Lỗi: Số ngày phải là số nguyên từ 1 đến 20',
        'Lỗi: Ngưỡng phải là số nguyên từ 0 đến 1000000',
        'Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.',
        'Tạm biệt!',
    ])


CHECKS = [
    ("Tổng theo khoảng và so với kỳ liền trước: đủ ngày, vừa đủ, không đủ", check_range_compare),
    ("Kỳ dùng nhiều điện nhất, các kỳ vượt ngưỡng", check_peak_over),
    ("300.000 ngày với kỳ 100.000 ngày trong 2 giây", check_big),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    '11',
    '13',
    '3',
    '11',
    '13',
    '3',
    '3',
    '5',
    '3',
    '8',
    '2',
    '4',
    '3',
    '4',
    '20',
    '5',
    '3',
    '50',
    '5',
    '3',
    '58',
    '4',
    '0',
    '5',
    '3',
    'abc',
    '9',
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
