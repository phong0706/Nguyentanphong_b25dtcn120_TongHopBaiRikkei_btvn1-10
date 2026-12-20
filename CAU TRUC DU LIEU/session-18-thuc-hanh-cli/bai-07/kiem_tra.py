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
import flash_sale
from flash_sale import make_servers, merge_v1, merge_v2, choose, allocate, benchmark


def codes(rows):
    return [r[1] for r in rows]


def server(rng, count, prefix):
    second, out = 36000, []
    for k in range(count):
        second += rng.randint(0, 2)
        out.append(("%02d:%02d:%02d" % (second // 3600, second // 60 % 60, second % 60), prefix + "%06d" % k, rng.randint(1, 3)))
    return out


def check_both():
    a, b = make_servers()
    sa, sb = list(a), list(b)
    want = ["SP10001", "SP10002", "SP10004", "SP10005", "SP10003", "SP10006", "SP10007", "SP10008"]
    r1, c1 = merge_v1(a, b)
    r2, c2 = merge_v2(a, b)
    assert codes(r1) == want and codes(r2) == want
    assert (c1, c2) == (15, 7), f"số phép so sánh ({c1}, {c2}), cần (15, 7)"
    assert a == sa and b == sb, "không được sửa hai máy chủ"
    for merge in (merge_v1, merge_v2):
        out, c = merge(a, [])
        assert out == a and out is not a
        assert merge([], []) == ([], 0)
    assert merge_v2(a, [])[1] == 0
    assert choose(" 1 ") is merge_v1 and choose("2") is merge_v2
    raises(ValueError, "Giải pháp phải là 1 hoặc 2", lambda: choose("3"))
    no_builtin_sort(flash_sale)


def check_same_random():
    rng = random.Random(70)
    for _ in range(200):
        a = server(rng, rng.randint(0, 12), "A")
        b = server(rng, rng.randint(0, 12), "B")
        assert merge_v1(a, b)[0] == merge_v2(a, b)[0]
    src = body_of(merge_v2)
    assert "merge_v1(" not in src and "sort_count(" not in src, "giải pháp 2 không được xếp lại"


def check_allocate():
    a, b = make_servers()
    merged = merge_v2(a, b)[0]
    assert allocate(merged, " 6 ") == [("SP10001", 2), ("SP10002", 1), ("SP10004", 1), ("SP10005", 2)]
    assert allocate(merged, "100") == [(c, q) for _, c, q in merged]
    for bad in ("0", "100001", "2.5", "x", ""):
        raises(ValueError, "Số hàng phải là số nguyên từ 1 đến 100000", lambda: allocate(merged, bad))
    assert allocate([], "5") == []


def check_fast():
    rng = random.Random(8)
    a, b = server(rng, 100000, "A"), server(rng, 100000, "B")
    out, c = run_limited(lambda: merge_v2(a, b), 2, "giải pháp 2: 200.000 đơn phải xong trong 2 giây")
    assert len(out) == 200000 and c < 200000
    assert all(out[k][0] <= out[k + 1][0] for k in range(len(out) - 1))
    rows = benchmark((2000, 4000))
    assert len(rows) == 2 and rows[1][3] > rows[1][4] and rows[1][1] > rows[1][2]


def check_cli():
    out = run_cli(120)
    appear_in_order(out, [
        "Máy chủ A:", "3. 10:00:03 | SP10005 | 3 sp", "Máy chủ B:", "5. 10:00:03 | SP10003 | 2 sp",
        "Giải pháp 2: 8 đơn, 7 phép so sánh", "Lỗi: Giải pháp phải là 1 hoặc 2", "Đang dùng giải pháp 1",
        "Giải pháp 1: 8 đơn, 15 phép so sánh", "SP10005 nhận 2 sp", "Giao cho 4 đơn",
        "Lỗi: Số hàng phải là số nguyên từ 1 đến 100000", "n | giải pháp 1 (ms) | giải pháp 2 (ms) | so sánh 1 | so sánh 2",
        "8000 |", "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.", "Tạm biệt!",
    ])


CHECKS = [
    ("Hai giải pháp: thứ tự, cùng thời điểm, số phép so sánh, không sửa", check_both),
    ("Hai giải pháp cùng kết quả trên 200 cặp ngẫu nhiên", check_same_random),
    ("Phân bổ hàng theo thứ tự đơn", check_allocate),
    ("Giải pháp 2: 200.000 đơn trong 2 giây; bảng đo", check_fast),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '3',
    '2',
    '3',
    '2',
    '1',
    '3',
    '4',
    '6',
    '4',
    '0',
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
