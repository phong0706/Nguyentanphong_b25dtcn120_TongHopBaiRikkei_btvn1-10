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
import cuoc_taxi
from cuoc_taxi import check_car, parse_km, tier_of, fare, many_trips


def slow_fare(car, tenths):
    rates, limits, total, low = cuoc_taxi.RATES[car], [10, 100, 300, 10 ** 9], 0, 0
    for k in range(4):
        if tenths > low:
            total += (min(tenths, limits[k]) - low) * rates[k] // 10
        low = limits[k]
    return total


def check_parse_tier():
    assert [parse_km(x) for x in (" 12.5 ", "10", "0.1", "999.9", "3.0")] == [125, 100, 1, 9999, 30]
    for bad in ("0", "0.0", "1000", "12.55", "1,5", "-3", "x", "", "5.", ".5"):
        raises(ValueError, "Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân", lambda: parse_km(bad))
    assert [tier_of(t) for t in (1, 10, 11, 100, 101, 300, 301, 9999)] == [0, 0, 1, 1, 2, 2, 3, 3], "ngưỡng thuộc bậc dưới"
    src = body_of(tier_of)
    assert "if " not in src and "for " not in src and "while " not in src, "tier_of phải dùng bisect, không if, không vòng lặp"
    assert check_car(" 7 ") == "7"
    raises(ValueError, "Loại xe phải là 4 hoặc 7", lambda: check_car("5"))


def check_fare():
    assert fare("4", 125) == 188200 and fare("4", 100) == 154200 and fare("4", 101) == 155560
    assert fare("4", 8) == 9600 and fare("4", 10) == 12000 and fare("4", 11) == 13580
    assert fare("4", 300) == 426200 and fare("4", 350) == 481200
    assert fare("7", 125) == 208900
    for car in ("4", "7"):
        for t in list(range(1, 400)) + [9999]:
            assert fare(car, t) == slow_fare(car, t), f"sai ở {t / 10} km"


def check_many_big():
    rows = many_trips("4", " 12.5; 0.8 ;; 31 ")
    assert rows == [(125, 2, 188200), (8, 0, 9600), (310, 3, 437200)]
    raises(ValueError, "Chuyến thứ 2: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân", lambda: many_trips("4", "3; 0; 5"))
    raises(ValueError, "Chưa nhập chuyến nào", lambda: many_trips("4", " ; "))
    rng = random.Random(20)
    text = "; ".join("%d.%d" % (rng.randint(0, 120), rng.randint(1, 9)) for _ in range(100000))
    out = run_limited(lambda: many_trips("7", text), 2, "100.000 chuyến phải xong trong 2 giây")
    assert len(out) == 100000 and all(r[2] == slow_fare("7", r[0]) for r in out[:2000])


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        "Bậc 1 (đến 1.0 km): 12.000đ/km", "Bậc 4 (trên 30.0 km): 11.000đ/km",
        "12.5 km | bậc 3 | 188.200đ", "10.0 km | bậc 2 | 154.200đ", "10.1 km | bậc 3 | 155.560đ",
        "Lỗi: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân", "Lỗi: Loại xe phải là 4 hoặc 7",
        "Đang tính cho xe 7 chỗ", "12.5 km | bậc 3 | 208.900đ", "Tổng 3 chuyến:",
        "Lỗi: Chuyến thứ 2: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", "Tạm biệt!",
    ])


CHECKS = [
    ("Đọc quãng đường; bậc ở đúng ngưỡng và ngưỡng + 0,1 km; tra bậc bằng bisect", check_parse_tier),
    ("Cước lũy tiến hai loại xe, so với cách tính từng bậc", check_fare),
    ("Nhiều chuyến, chuyến sai, 100.000 chuyến trong 2 giây", check_many_big),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '3',
    '12.5',
    '3',
    '10',
    '3',
    '10.1',
    '3',
    '12.55',
    '2',
    '5',
    '2',
    '7',
    '3',
    '12.5',
    '4',
    '12.5; 0.8; 31',
    '4',
    '3; 0; 5',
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
