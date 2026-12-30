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
from doanh_thu_rap import make_sales, build_prefix, tickets_between, average_between, add_day


def check_prefix_sum():
    sales = make_sales()
    copy = list(sales)
    prefix = build_prefix(sales)
    assert len(prefix) == 15 and prefix[0] == 0 and prefix[1] == 120 and prefix[-1] == sum(sales)
    assert sales == copy
    for first in range(1, 15):
        for last in range(first, 15):
            assert tickets_between(prefix, first, last) == sum(sales[first - 1:last]), (first, last)
    assert tickets_between(prefix, 7, 7) == 310, "khoảng một ngày"
    raises(ValueError, "Khoảng ngày không hợp lệ: 9 - 3", lambda: tickets_between(prefix, 9, 3))
    assert build_prefix([]) == [0]
    no_scan(tickets_between, "sum(")


def check_average_add():
    sales = make_sales()
    prefix = build_prefix(sales)
    assert average_between(prefix, 1, 3) == 98.3 and average_between(prefix, 5, 5) == 210.0
    assert average_between(prefix, 1, 14) == round(sum(sales) / 14, 1)
    raises(ValueError, "Khoảng ngày không hợp lệ: 2 - 1", lambda: average_between(prefix, 2, 1))
    same = prefix
    assert add_day(sales, prefix, " 200 ") == 15 and sales[-1] == 200
    assert prefix is same and prefix == build_prefix(sales), "prefix phải được cập nhật tại chỗ sau khi thêm ngày"
    assert tickets_between(prefix, 14, 15) == 530
    assert add_day(sales, prefix, "0") == 16 and prefix[-1] == prefix[-2]
    for bad in ("-5", "100001", "12.5", "abc", ""):
        raises(ValueError, "Số vé phải là số nguyên từ 0 đến 100000", lambda: add_day(sales, prefix, bad))
    assert len(sales) == 16 and len(prefix) == 17, "dữ liệu sai thì không thêm"
    src = body_of(add_day)
    assert "build_prefix" not in src and "for " not in src, "add_day chỉ cần một lần append, không dựng lại cả mảng"


def check_big():
    rng = random.Random(22)
    sales = [rng.randint(0, 900) for _ in range(300000)]
    prefix = run_limited(lambda: build_prefix(sales), 2, "dựng mảng cộng dồn cho 300.000 ngày phải xong trong 2 giây")
    qs = []
    for _ in range(200000):
        a, b = rng.randint(1, 300000), rng.randint(1, 300000)
        qs.append((min(a, b), max(a, b)))
    res = run_limited(lambda: [tickets_between(prefix, a, b) for a, b in qs], 2, "200.000 câu hỏi phải xong trong 2 giây: mỗi câu một phép trừ")
    for (a, b), got in zip(qs[:5], res[:5]):
        assert got == sum(sales[a - 1:b])


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        'Ngày 14: 330 vé',
        'Có 14 ngày',
        'Ngày 5 đến 7: 860 vé',
        'Ngày 7 đến 7: 310 vé',
        'Lỗi: Khoảng ngày không hợp lệ: 9 - 3',
        'Lỗi: Ngày phải là số nguyên từ 1 đến 14',
        'Trung bình ngày 1 đến 14: 192.1 vé/ngày',
        'Trung bình ngày 13 đến 14: 345.0 vé/ngày',
        'Đã thêm ngày 15: 200 vé',
        'Ngày 14 đến 15: 530 vé',
        'Lỗi: Số vé phải là số nguyên từ 0 đến 100000',
        'Lỗi: Ngày phải là số nguyên từ 1 đến 15',
        'Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.',
        'Tổng 2890 vé trong 15 ngày. Tạm biệt!',
    ])


CHECKS = [
    ("Mảng cộng dồn và tổng vé trong khoảng: một ngày, cả kỳ, khoảng ngược; một phép trừ", check_prefix_sum),
    ("Trung bình trong khoảng, thêm ngày mới cập nhật tại chỗ", check_average_add),
    ("300.000 ngày và 200.000 câu hỏi trong 2 giây", check_big),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    '5',
    '7',
    '2',
    '7',
    '7',
    '2',
    '9',
    '3',
    '2',
    '0',
    '3',
    '1',
    '14',
    '3',
    '13',
    '14',
    '4',
    '200',
    '2',
    '14',
    '15',
    '4',
    '-5',
    '2',
    '16',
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
