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
import ve_khu_hoi
from ve_khu_hoi import make_flights, best_pair_v1, best_pair_v2, choose, many_budgets, check_budget, benchmark


def check_both():
    outs, rets = make_flights()
    so, sr = list(outs), list(rets)
    for find in (best_pair_v1, best_pair_v2):
        assert find(outs, rets, 3000000) == ("QH203", "QH202", 2980000), "cùng tổng: mã đi nhỏ hơn, rồi mã về nhỏ hơn"
        assert find(outs, rets, 1880000) == ("QH205", "QH204", 1880000), "tổng đúng bằng ngân sách vẫn được"
        assert find(outs, rets, 1879999) is None and find(outs, rets, 1) is None
        assert find(outs, rets, 100000000) == ("QH207", "QH210", 4680000)
        assert find([], rets, 5000000) is None and find(outs, [], 5000000) is None
        assert outs == so and rets == sr, "không được sửa hai danh sách chuyến"
    assert choose(" 1 ") is best_pair_v1 and choose("2") is best_pair_v2
    raises(ValueError, "Giải pháp phải là 1 hoặc 2", lambda: choose("3"))


def check_same_random():
    rng = random.Random(77)
    for _ in range(300):
        outs = [("D%02d" % k, rng.randrange(1, 30) * 100000) for k in range(rng.randint(0, 9))]
        rets = [("V%02d" % k, rng.randrange(1, 30) * 100000) for k in range(rng.randint(0, 9))]
        budget = rng.randrange(1, 60) * 100000
        assert best_pair_v1(outs, rets, budget) == best_pair_v2(outs, rets, budget), (outs, rets, budget)
    src = body_of(best_pair_v2)
    assert "best_pair_v1(" not in src, "giải pháp 2 không được gọi giải pháp 1"


def check_many():
    outs, rets = make_flights()
    got = many_budgets(best_pair_v2, outs, rets, " 3.000.000; 1800000 ;; 1880000 ")
    assert got == [(3000000, ("QH203", "QH202", 2980000)), (1800000, None), (1880000, ("QH205", "QH204", 1880000))]
    raises(ValueError, "Ngân sách thứ 2: Ngân sách phải là số nguyên từ 1 đến 100000000", lambda: many_budgets(best_pair_v2, outs, rets, "5; 0; 7"))
    raises(ValueError, "Chưa nhập ngân sách nào", lambda: many_budgets(best_pair_v2, outs, rets, " ; "))
    assert check_budget(" 1.880.000 ") == 1880000


def check_fast():
    rng = random.Random(8)
    outs = [("D%05d" % k, rng.randrange(500000, 5000001, 10000)) for k in range(20000)]
    rets = [("V%05d" % k, rng.randrange(500000, 5000001, 10000)) for k in range(20000)]
    got = run_limited(lambda: best_pair_v2(outs, rets, 3333333), 2, "giải pháp 2: 20.000 chuyến mỗi chiều phải xong trong 2 giây")
    assert got is not None and got[2] <= 3333333
    rows = benchmark((150, 300))
    assert len(rows) == 2 and rows[1][1] > rows[1][2]


def check_cli():
    out = run_cli(120)
    appear_in_order(out, [
        "Chiều đi:", "QH205 | 990.000đ", "Chiều về:", "QH210 | 2.490.000đ",
        "3.000.000đ: QH203 + QH202 = 2.980.000đ", "Lỗi: Giải pháp phải là 1 hoặc 2", "Đang dùng giải pháp 1",
        "1.880.000đ: QH205 + QH204 = 1.880.000đ", "1.800.000đ: không có cặp vé nào",
        "Lỗi: Ngân sách phải là số nguyên từ 1 đến 100000000", "Lỗi: Ngân sách thứ 2: Ngân sách phải là số nguyên từ 1 đến 100000000",
        "n | giải pháp 1 (ms) | giải pháp 2 (ms)", "1200 |", "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.", "Tạm biệt!",
    ])


CHECKS = [
    ("Hai giải pháp: cùng tổng, đúng bằng ngân sách, không có cặp, rỗng, không sửa", check_both),
    ("Hai giải pháp cùng kết quả trên 300 bộ ngẫu nhiên", check_same_random),
    ("Nhiều ngân sách, ngân sách sai", check_many),
    ("Giải pháp 2: 20.000 chuyến mỗi chiều trong 2 giây; bảng đo", check_fast),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '3',
    '3000000',
    '2',
    '3',
    '2',
    '1',
    '3',
    '1.880.000',
    '4',
    '3000000; 1800000',
    '3',
    '-5',
    '4',
    '5; 0; 7',
    '5',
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
