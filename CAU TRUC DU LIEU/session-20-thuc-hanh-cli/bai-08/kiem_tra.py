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
import toc_do_boc_do
from toc_do_boc_do import make_ships, hours_needed, min_speed_v1, min_speed_v2, choose, add_ship, benchmark


def brute(ships, hours):
    s = 1
    while hours_needed(ships, s) > hours:
        s += 1
    return s


def check_both():
    run_limited(_check_both, 10, "vòng lặp không dừng: kiểm tra cách cập nhật lo, hi")


def _check_both():
    ships = make_ships()
    copy = list(ships)
    want = brute(ships, 20)
    for find in (min_speed_v1, min_speed_v2):
        s, _ = find(ships, 20)
        assert s == want and hours_needed(ships, s) <= 20 < hours_needed(ships, s - 1), "phải là tốc độ NHỎ NHẤT còn kịp"
        assert find(ships, 5)[0] == 610, "số giờ bằng số tàu: tốc độ bằng tàu lớn nhất"
        assert find(ships, 10000)[0] == 1
        raises(ValueError, "Không thể xong 5 tàu trong 4 giờ", lambda: find(ships, 4))
        raises(ValueError, "Chưa có tàu nào", lambda: find([], 10))
        assert find([("GMD09", 1)], 1) == (1, find([("GMD09", 1)], 1)[1])
    assert ships == copy
    assert min_speed_v1(ships, 20)[1] == want and min_speed_v2(ships, 20)[1] <= 10
    assert choose(" 1 ") is min_speed_v1 and choose("2") is min_speed_v2
    raises(ValueError, "Giải pháp phải là 1 hoặc 2", lambda: choose("0"))


def check_same_random():
    run_limited(_check_same_random, 10, "vòng lặp không dừng: kiểm tra cách cập nhật lo, hi")


def _check_same_random():
    rng = random.Random(88)
    for _ in range(300):
        ships = [("T%d" % k, rng.randint(1, 60)) for k in range(rng.randint(1, 7))]
        hours = rng.randint(len(ships), 60)
        assert min_speed_v1(ships, hours)[0] == min_speed_v2(ships, hours)[0], (ships, hours)
    src = body_of(min_speed_v2)
    assert "min_speed_v1(" not in src, "giải pháp 2 không được gọi giải pháp 1"


def check_add():
    ships = make_ships()
    assert add_ship(ships, " gmd06 ", " 200 ") == "GMD06" and ships[-1] == ("GMD06", 200)
    raises(ValueError, "Mã tàu đã có: GMD03", lambda: add_ship(ships, "gmd03", "5"))
    raises(ValueError, "Mã tàu phải có dạng GMD và 2 chữ số", lambda: add_ship(ships, "GM07", "5"))
    for bad in ("0", "5001", "-3", "x", ""):
        raises(ValueError, "Số container phải là số nguyên từ 1 đến 5000", lambda: add_ship(ships, "GMD07", bad))
    assert len(ships) == 6


def check_fast():
    rng = random.Random(8)
    ships = [("T%06d" % k, rng.randint(1, 5000)) for k in range(100000)]
    s, checks = run_limited(lambda: min_speed_v2(ships, 250000), 3, "giải pháp 2: 100.000 tàu phải xong trong 3 giây")
    assert hours_needed(ships, s) <= 250000 < hours_needed(ships, s - 1) and checks <= 13
    rows = run_limited(lambda: benchmark((50, 100)), 10, "chức năng đo không dừng: kiểm tra hai giải pháp")
    assert len(rows) == 2 and rows[1][3] > rows[1][4]


def check_cli():
    out = run_cli(60)
    appear_in_order(out, [
        "GMD03 | 610 container", "Tốc độ nhỏ nhất: 90 container/giờ", "Giải pháp 2: ",
        "Lỗi: Giải pháp phải là 1 hoặc 2", "Đang dùng giải pháp 1", "Tốc độ nhỏ nhất: 610 container/giờ, tổng 5/5 giờ",
        "Lỗi: Không thể xong 5 tàu trong 4 giờ", "Lỗi: Số giờ phải là số nguyên từ 1 đến 10000",
        "Đã thêm GMD06", "Lỗi: Mã tàu đã có: GMD02", "Lỗi: Số container phải là số nguyên từ 1 đến 5000",
        "n | giải pháp 1 (ms) | giải pháp 2 (ms) | kiểm tra 1 | kiểm tra 2", "400 |",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.", "Tạm biệt!",
    ])


CHECKS = [
    ("Hai giải pháp: đúng nhỏ nhất, số giờ bằng số tàu, rất dư giờ, không thể, không có tàu", check_both),
    ("Hai giải pháp cùng kết quả trên 300 bộ ngẫu nhiên", check_same_random),
    ("Thêm tàu và thông báo lỗi", check_add),
    ("Giải pháp 2: 100.000 tàu trong 3 giây; bảng đo", check_fast),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '4',
    '20',
    '3',
    '7',
    '3',
    '1',
    '4',
    '5',
    '4',
    '4',
    '4',
    '0',
    '2',
    'gmd06',
    '200',
    '2',
    'GMD02',
    '50',
    '2',
    'GMD07',
    '6000',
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
