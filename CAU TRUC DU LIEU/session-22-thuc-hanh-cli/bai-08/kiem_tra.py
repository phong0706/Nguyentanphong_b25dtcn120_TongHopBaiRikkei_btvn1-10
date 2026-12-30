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
from dong_tien import make_flows, worst_period_v1, worst_period_v2, choose, scan_many, benchmark


def ref(flows, k):
    if k <= 0 or k > len(flows):
        return None
    sums = [sum(flows[s:s + k]) for s in range(len(flows) - k + 1)]
    return sums.index(min(sums)) + 1, min(sums)


def check_both():
    flows = make_flows()
    copy = list(flows)
    for func in (worst_period_v1, worst_period_v2):
        name = func.__name__
        for k in range(1, 16):
            assert func(flows, k) == ref(flows, k), "%s sai với kỳ %d ngày" % (name, k)
        assert func(flows, 15) == (1, sum(flows)), name + ": kỳ bằng cả dữ liệu"
        assert func([4, 9, 6], 2) == (1, 13), name + ": mọi tổng đều dương, không được trả 0"
        assert func([-3, -3, -3], 1) == (1, -3), name + ": bằng nhau chọn kỳ sớm nhất"
        assert func([5, -2, -2, 5, -4], 2) == (2, -4), name + ": bằng nhau chọn kỳ sớm nhất"
        assert func(flows, 0) is None and func(flows, 16) is None and func([], 1) is None and func(flows, -2) is None
        assert flows == copy, name + " không được sửa list"
    rng = random.Random(22)
    for _ in range(300):
        fl = [rng.randint(-9, 9) for _ in range(rng.randint(0, 12))]
        k = rng.randint(-1, 13)
        want = ref(fl, k)
        assert worst_period_v1(fl, k) == want and worst_period_v2(fl, k) == want, (fl, k)


def check_choose_many():
    assert choose(" 1 ") is worst_period_v1 and choose("2") is worst_period_v2
    for bad in ("0", "", "ba"):
        raises(ValueError, "Giải pháp phải là 1 hoặc 2", lambda: choose(bad))
    flows = make_flows()
    got = scan_many(worst_period_v2, flows, " 3 ; 1;; 15")
    assert got == [(3,) + ref(flows, 3), (1,) + ref(flows, 1), (15,) + ref(flows, 15)]
    calls = []

    def spy(fl, k):
        calls.append(k)
        return 1, 0

    assert scan_many(spy, flows, "2; 4") == [(2, 1, 0), (4, 1, 0)] and calls == [2, 4], "scan_many phải dùng hàm được truyền vào"
    raises(ValueError, "Chưa nhập số ngày nào", lambda: scan_many(worst_period_v2, flows, ";"))
    raises(ValueError, "Số thứ 2: Số ngày phải là số nguyên từ 1 đến 15", lambda: scan_many(worst_period_v2, flows, "3; 16"))


def check_fast():
    rng = random.Random(22)
    flows = [rng.randint(-50, 50) for _ in range(300000)]
    got = run_limited(lambda: worst_period_v2(flows, 100000), 2, "giải pháp 2 với 300.000 ngày, kỳ 100.000 ngày phải xong trong 2 giây")
    total = sum(flows[:100000])
    best = (1, total)
    for right in range(100000, 300000):
        total += flows[right] - flows[right - 100000]
        if total < best[1]:
            best = (right - 100000 + 2, total)
    assert got == best
    rows = benchmark((400, 800))
    assert [r[0] for r in rows] == [400, 800] and all(len(r) == 3 and r[1] > 0 and r[2] > 0 for r in rows)


def check_cli():
    out = run_cli(120)
    lines = [
        'Có 15 ngày',
        'Kỳ 3 ngày: ngày 6 đến 8, dòng tiền ròng -41 triệu',
        'Kỳ 1 ngày: ngày 15 đến 15, dòng tiền ròng -20 triệu',
        'Lỗi: Giải pháp phải là 1 hoặc 2',
        'Đang dùng giải pháp 1',
        'Kỳ 15 ngày: ngày 1 đến 15, dòng tiền ròng -13 triệu',
        'Kỳ 3 ngày: ngày 6 đến 8, dòng tiền ròng -41 triệu',
        'Kỳ 5 ngày: ngày 4 đến 8, dòng tiền ròng -24 triệu',
        'Kỳ 7 ngày: ngày 2 đến 8, dòng tiền ròng -37 triệu',
        'Lỗi: Số ngày phải là số nguyên từ 1 đến 15',
        'Lỗi: Số thứ 2: Số ngày phải là số nguyên từ 1 đến 15',
        'Lỗi: Chưa nhập số ngày nào',
        'Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.',
        'n | giải pháp 1 (ms) | giải pháp 2 (ms)',
        'Tạm biệt!',
    ]
    appear_in_order(out, lines[:-1] + ["n=8000 |", lines[-1]])


CHECKS = [
    ("Hai giải pháp cùng kết quả: tổng âm, tổng dương, bằng nhau chọn sớm nhất, k không hợp lệ", check_both),
    ("Chọn giải pháp, tìm cho nhiều độ dài kỳ, dữ liệu sai", check_choose_many),
    ("Giải pháp 2: 300.000 ngày trong 2 giây; bảng đo", check_fast),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '3',
    '3',
    '3',
    '1',
    '2',
    '5',
    '2',
    '1',
    '3',
    '15',
    '4',
    '3; 5; 7',
    '3',
    '0',
    '4',
    '3; 16',
    '4',
    ';',
    '8',
    '5',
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
