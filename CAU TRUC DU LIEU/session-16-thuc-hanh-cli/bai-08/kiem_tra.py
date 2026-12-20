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
import tai_xe_gan
from tai_xe_gan import make_drivers, add_driver, nearest_v1, nearest_v2, benchmark


def check_add_and_k():
    d = make_drivers()
    assert add_driver(d, " ah207 ", "0") == "AH207" and d[-1] == ["AH207", 0]
    raises(ValueError, "Tài xế đã có: AH201", lambda: add_driver(d, "ah201", "5"))
    raises(ValueError, "Mã tài xế phải có dạng AH và 3 chữ số", lambda: add_driver(d, "GR201", "5"))
    for bad in ("-1", "20001", "1.5", "x"):
        raises(ValueError, "Khoảng cách phải là số nguyên từ 0 đến 20000", lambda: add_driver(d, "AH299", bad))
    for func in (nearest_v1, nearest_v2):
        for bad in ("0", "8", "x"):
            raises(ValueError, "Số tài xế phải từ 1 đến 7", lambda: func(d, bad))


def check_both():
    d = make_drivers()
    snapshot = [x[:] for x in d]
    for func in (nearest_v1, nearest_v2):
        assert func(d, "3") == [["AH205", 120], ["AH202", 650], ["AH204", 650]], func.__name__
        assert func(d, " 6 ")[-1] == ["AH203", 3200]
    assert d == snapshot
    no_builtin_sort(tai_xe_gan)


def check_random_same():
    rng = random.Random(80)
    for _ in range(300):
        d = [["AH%03d" % k, rng.randint(0, 50)] for k in range(rng.randint(1, 15))]
        k = str(rng.randint(1, min(10, len(d))))
        assert nearest_v1(d, k) == nearest_v2(d, k) == sorted(d, key=lambda x: (x[1], x[0]))[:int(k)]


def check_v2_fast():
    rng = random.Random(9)
    big = [["AH%03d" % (j % 1000), rng.randint(0, 20000)] for j in range(50000)]
    out = run_limited(lambda: nearest_v2(big, "5"), 1, "giải pháp 2: 50.000 tài xế, k = 5 phải xong trong 1 giây")
    assert [x[1] for x in out] == sorted(x[1] for x in big)[:5]
    src = body_of(nearest_v2)
    assert "nearest_v1" not in src, "giải pháp 2 phải khác cách làm"
    rows = benchmark((500, 1000))
    assert len(rows) == 2 and rows[1][1] > rows[1][2]


def check_cli():
    out = run_cli(60)
    appear_in_order(out, [
        "Giải pháp 2: AH205 (120 m), AH202 (650 m), AH204 (650 m)", "Lỗi: Số tài xế phải từ 1 đến 6",
        "Đã thêm AH207", "Lỗi: Tài xế đã có: AH201", "Lỗi: Khoảng cách phải là số nguyên từ 0 đến 20000",
        "Đang dùng giải pháp 1", "Giải pháp 1: AH207 (0 m), AH205 (120 m)", "Lỗi: Giải pháp phải là 1 hoặc 2",
        "n | giải pháp 1 (ms) | giải pháp 2 (ms)", "4000 |", "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", "Tạm biệt!",
    ])


CHECKS = [
    ("Thêm tài xế, kiểm tra k", check_add_and_k),
    ("Hai giải pháp đúng, cùng giá trị bằng nhau theo mã", check_both),
    ("Hai giải pháp cùng kết quả trên 300 bộ ngẫu nhiên", check_random_same),
    ("Giải pháp 2: 50.000 tài xế trong 1 giây", check_v2_fast),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '3',
    '1',
    '7',
    '2',
    'ah207',
    '0',
    '2',
    'AH201',
    '500',
    '2',
    'AH208',
    '25000',
    '3',
    '1',
    '1',
    '2',
    '3',
    '5',
    '4',
    'x',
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
