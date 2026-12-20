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
import hoan_hang
from hoan_hang import make_queue, comes_first, rank_v1, rank_v2, choose, add_request, process, benchmark, make_fake_queue


def codes(rows):
    return [r[0] for r in rows]


def check_both():
    q = make_queue()
    snapshot = list(q)
    want = ["RT1006", "RT1002", "RT1004", "RT1005", "RT1003", "RT1001"]
    assert codes(rank_v1(q)) == want and codes(rank_v2(q)) == want
    assert q == snapshot, "không được sửa hàng chờ"
    one = [q[0]]
    for rank in (rank_v1, rank_v2):
        out = rank(one)
        assert out == one and out is not one and rank([]) == []
    assert comes_first(q[1], q[3]) and not comes_first(q[3], q[1]) and comes_first(q[1], q[1])
    src1 = body_of(rank_v1)
    assert "rank_v1(" in src1 and "sorted(" not in src1 and ".sort(" not in src1, "giải pháp 1: Merge sort tự viết"
    src2 = body_of(rank_v2)
    assert "sorted(" in src2 and "key=" in src2 and "reverse" not in src2
    assert choose(" 1 ") is rank_v1 and choose("2") is rank_v2
    raises(ValueError, "Giải pháp phải là 1 hoặc 2", lambda: choose("0"))


def check_same_random():
    rng = random.Random(80)
    for _ in range(200):
        q = make_fake_queue(rng, rng.randint(0, 20))
        q = [(c, v, d % 4, m % 300) for c, v, d, m in q]  # nhiều yêu cầu bằng nhau ở vài tiêu chí
        assert rank_v1(q) == rank_v2(q)


def check_add_process():
    q = make_queue()
    assert add_request(q, "rt1007", " C ", "4", "300") == "RT1007" and q[-1] == ("RT1007", True, 4, 300)
    assert codes(rank_v1(q))[:2] == ["RT1006", "RT1007"]
    raises(ValueError, "Mã yêu cầu phải có dạng RT và 4 chữ số", lambda: add_request(q, "RX1008", "x", "x", "x"))
    raises(ValueError, "Mã yêu cầu đã có: RT1001", lambda: add_request(q, "RT1001", "x", "x", "x"))
    raises(ValueError, "Khách VIP phải nhập c hoặc k", lambda: add_request(q, "RT1008", "có", "x", "x"))
    raises(ValueError, "Số ngày chờ phải từ 0 đến 60", lambda: add_request(q, "RT1008", "k", "61", "x"))
    raises(ValueError, "Giá trị đơn phải từ 1 đến 100000 (nghìn đồng)", lambda: add_request(q, "RT1008", "k", "0", "0"))
    assert codes(process(q, " 3 ", rank_v2)) == ["RT1006", "RT1007", "RT1002"]
    assert codes(q) == ["RT1001", "RT1003", "RT1004", "RT1005"], "còn lại giữ thứ tự gửi"
    for bad in ("0", "5", "x"):
        raises(ValueError, "Số yêu cầu phải từ 1 đến 4", lambda: process(q, bad, rank_v1))
    process(q, "4", rank_v1)
    raises(ValueError, "Không còn yêu cầu nào", lambda: process(q, "1", rank_v1))


def check_big():
    q = make_fake_queue(random.Random(9), 20000)
    out = run_limited(lambda: rank_v1(q), 3, "giải pháp 1: 20.000 yêu cầu phải xếp xong trong 3 giây")
    assert out == rank_v2(q)
    rows = benchmark((5000, 10000))
    assert len(rows) == 2 and rows[1][1] > rows[1][2]


def check_cli():
    out = run_cli(120)
    appear_in_order(out, [
        "1. RT1006 | VIP | chờ 4 ngày | 300k", "4. RT1005 | thường | chờ 7 ngày | 150k", "Đã thêm RT1007",
        "Lỗi: Khách VIP phải nhập c hoặc k", "Đang dùng giải pháp 2", "Đã xử lý:",
        "2. RT1002 | VIP | chờ 2 ngày | 1200k", "Còn 5 yêu cầu", "1. RT1004 | VIP | chờ 2 ngày | 1200k",
        "Lỗi: Số yêu cầu phải từ 1 đến 5", "n | giải pháp 1 (ms) | giải pháp 2 (ms)", "20000 |",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.", "Tạm biệt!",
    ])


CHECKS = [
    ("Hai giải pháp: thứ tự ưu tiên, list mới, cách làm đúng yêu cầu", check_both),
    ("Hai giải pháp cùng kết quả trên 200 hàng chờ ngẫu nhiên", check_same_random),
    ("Thêm yêu cầu, xử lý k yêu cầu", check_add_process),
    ("Giải pháp 1: 20.000 yêu cầu trong 3 giây; bảng đo", check_big),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    'RT1007',
    'k',
    '3',
    '100',
    '2',
    'RT1008',
    'có',
    '1',
    '1',
    '4',
    '2',
    '3',
    '2',
    '1',
    '3',
    '9',
    '5',
    '0',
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
