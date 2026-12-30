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
import combo_qua
from combo_qua import make_items, slow_combo, slow_many, build_index, fast_combo, fast_many, add_item, benchmark


def check_same():
    items = make_items()
    copy = list(items)
    index = build_index(items)
    assert index[60] == [1, 3, 8] and index[180] == [0, 5] and index[420] == [4] and len(index) == 6
    for budget in range(60, 900, 15):
        assert fast_combo(items, index, budget) == slow_combo(items, budget), "ngân sách %d" % budget
    assert fast_combo(items, index, 300) == (0, 7), "300: bản cũ trả Bình sữa + Sách vải (i nhỏ nhất); duyệt một lượt kiểu Lesson 03 sẽ ra Yếm ăn + Gấu bông"
    assert fast_combo(items, index, 240) == (0, 1)
    assert fast_combo(items, index, 120) == (1, 3), "ba món giá 60: cặp đầu tiên là vị trí 1 và 3"
    assert fast_combo(items, index, 840) is None, "chỉ một món giá 420: không ghép với chính nó"
    assert fast_combo(items, index, 90) is None and fast_combo([], {}, 100) is None
    assert items == copy
    rng = random.Random(22)
    for _ in range(300):
        its = [("C%d" % k, "x", rng.randint(1, 8) * 10) for k in range(rng.randint(0, 10))]
        bs = [rng.randint(2, 16) * 10 for _ in range(4)]
        assert fast_many(its, bs) == slow_many(its, bs), (its, bs)


def check_add():
    items = make_items()
    index = build_index(items)
    same = index
    assert add_item(items, index, " Nôi vải ", "420") == ("CC10", "Nôi vải", 420)
    assert index is same and index[420] == [4, 9] and len(items) == 10
    assert fast_combo(items, index, 840) == (4, 9), "món mới thêm phải có trong chỉ mục"
    assert add_item(items, index, "Núm ti", "35") == ("CC11", "Núm ti", 35) and index[35] == [10]
    assert index == build_index(items), "chỉ mục sau khi thêm phải giống chỉ mục dựng lại"
    raises(ValueError, "Tên món quà phải có từ 1 đến 30 ký tự", lambda: add_item(items, index, "  ", "100"))
    raises(ValueError, "Ngân sách phải là số nguyên từ 1 đến 100000", lambda: add_item(items, index, "Nôi", "abc"))
    assert len(items) == 11 and index == build_index(items), "dữ liệu sai thì không thêm"
    src = body_of(add_item)
    assert "build_index" not in src, "add_item cập nhật chỉ mục tại chỗ, không dựng lại"


def check_fast():
    rng = random.Random(22)
    items = [("X%d" % k, "x", rng.randint(1, 100000) * 2) for k in range(100000)]
    budgets = [2 * k + 1 for k in range(1, 9)] + [items[99998][2] + items[99999][2]]
    calls = []
    real = combo_qua.build_index

    def counting(its):
        calls.append(1)
        return real(its)

    combo_qua.build_index = counting
    try:
        res = run_limited(lambda: fast_many(items, budgets), 3, "100.000 món, 9 ngân sách (8 ngân sách lẻ không có combo) phải xong trong 3 giây")
    finally:
        combo_qua.build_index = real
    assert len(calls) == 1, "fast_many phải dựng chỉ mục đúng MỘT lần (đang dựng %d lần)" % len(calls)
    assert res[:8] == [None] * 8 and res[8] is not None and items[res[8][0]][2] + items[res[8][1]][2] == budgets[8]
    rows = benchmark((100, 200), 6)
    assert [r[0] for r in rows] == [100, 200] and all(len(r) == 3 and r[1] > 0 and r[2] > 0 for r in rows)


def check_cli():
    out = run_cli(120)
    lines = [
        'Có 9 món',
        'Ngân sách 300: CC01 Bình sữa (180) + CC08 Sách vải (120)',
        'Ngân sách 120: CC02 Yếm ăn (60) + CC04 Khăn sữa (60)',
        'Ngân sách 840: không có combo',
        'Lỗi: Ngân sách phải là số nguyên từ 1 đến 100000',
        'Đã thêm CC10 | Nôi vải | 420',
        'Ngân sách 840: CC05 Xe đẩy mini (420) + CC10 Nôi vải (420)',
        'Lỗi: Tên món quà phải có từ 1 đến 30 ký tự',
        'Lỗi: Ngân sách phải là số nguyên từ 1 đến 100000',
        'Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.',
        'n | bản cũ (ms) | bản mới (ms)',
        'Tạm biệt!',
    ]
    appear_in_order(out, lines[:-1] + ["n=2000 |", lines[-1]])


CHECKS = [
    ("Bản mới trả đúng cặp của bản cũ: giá trùng, không ghép với chính nó, không có combo", check_same),
    ("Thêm món quà cập nhật chỉ mục tại chỗ", check_add),
    ("100.000 món trong 3 giây; dựng chỉ mục một lần; bảng đo", check_fast),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    '300',
    '2',
    '120',
    '2',
    '840',
    '2',
    '0',
    '3',
    'Nôi vải',
    '420',
    '2',
    '840',
    '3',
    '',
    '100',
    '3',
    'Núm ti',
    'abc',
    '8',
    '4',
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
