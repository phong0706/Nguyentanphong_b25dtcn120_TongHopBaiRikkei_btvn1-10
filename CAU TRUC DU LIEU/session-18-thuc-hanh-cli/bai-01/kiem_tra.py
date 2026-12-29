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
import kho_trang_suc
from kho_trang_suc import make_stock, check_code, find_item, insert_position, add_item


def check_find():
    run_limited(_check_find, 10, "vòng lặp không dừng: kiểm tra cách cập nhật lo, hi")


def _check_find():
    items = make_stock()
    copy = list(items)
    assert find_item(items, "PNJ1017") == (3, 1)
    assert find_item(items, "PNJ1003") == (0, 3), "mã đầu: (0, 3)"
    assert find_item(items, "PNJ1030") == (6, 3), "mã cuối: (6, 3)"
    for k, (code, _) in enumerate(items):
        assert find_item(items, code)[0] == k
    assert find_item(items, "PNJ1020") == (None, 3)
    assert find_item(items, "PNJ1000") == (None, 3) and find_item(items, "PNJ1099") == (None, 3)
    assert find_item([], "PNJ1003") == (None, 0)
    assert find_item([("PNJ1003", "x")], "PNJ1003") == (0, 1)
    assert items == copy, "không được sửa danh sách"
    no_bisect(kho_trang_suc)
    src = body_of(find_item)
    assert " in " not in src and ".index(" not in src, "find_item phải tự tìm nhị phân, không dùng in, index()"


def check_insert_add():
    run_limited(_check_insert_add, 10, "vòng lặp không dừng: kiểm tra cách cập nhật lo, hi")


def _check_insert_add():
    items = make_stock()
    assert [insert_position(items, c) for c in ("PNJ1000", "PNJ1003", "PNJ1020", "PNJ1030", "PNJ1099")] == [0, 0, 4, 6, 7]
    assert insert_position([], "PNJ1003") == 0
    assert check_code(" pnj1005 ") == "PNJ1005"
    for bad in ("PNJ100", "PN10050", "PNJ10a5", "", "PNJ10055"):
        raises(ValueError, "Mã sản phẩm phải có dạng PNJ và 4 chữ số", lambda: check_code(bad))
    assert add_item(items, "pnj1020", " Đồng hồ nữ ") == ("PNJ1020", 4)
    assert add_item(items, "PNJ1001", "Kiềng vàng") == ("PNJ1001", 0)
    assert add_item(items, "PNJ1040", "Trâm cài") == ("PNJ1040", 9)
    assert [c for c, _ in items] == sorted(c for c, _ in items) and len(items) == 10
    raises(ValueError, "Mã sản phẩm đã có: PNJ1008", lambda: add_item(items, "pnj1008", "x"))
    raises(ValueError, "Tên sản phẩm phải có từ 1 đến 30 ký tự", lambda: add_item(items, "PNJ1050", "   "))
    raises(ValueError, "Tên sản phẩm phải có từ 1 đến 30 ký tự", lambda: add_item(items, "PNJ1050", "x" * 31))
    assert len(items) == 10, "lỗi thì không được thêm"
    empty = []
    assert add_item(empty, "PNJ1005", "Nhẫn") == ("PNJ1005", 0)


def check_big():
    rng = random.Random(20)
    codes = sorted(rng.sample(range(10000), 9000))
    items = [("PNJ%04d" % c, "SP") for c in codes]
    where = {c: k for k, (c, _) in enumerate(items)}
    queries = ["PNJ%04d" % rng.randrange(10000) for _ in range(20000)]

    def run():
        return [find_item(items, q) for q in queries]
    res = run_limited(run, 2, "20.000 lần tra trên 9.000 mã phải xong trong 2 giây")
    for q, (pos, steps) in zip(queries, res):
        assert pos == where.get(q) and 1 <= steps <= 14, "tra sai hoặc quá nhiều lần xét"


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        "0. PNJ1003 | Nhẫn vàng 18K", "6. PNJ1030 | Vòng tay bạc",
        "Tìm thấy PNJ1017 | Lắc tay vàng trắng ở vị trí 3 (1 lần xét)", "Tìm thấy PNJ1003 | Nhẫn vàng 18K ở vị trí 0 (3 lần xét)",
        "Không có PNJ1020 (3 lần xét)", "Lỗi: Mã sản phẩm phải có dạng PNJ và 4 chữ số",
        "Đã thêm PNJ1020 ở vị trí 4", "Lỗi: Mã sản phẩm đã có: PNJ1008", "Lỗi: Tên sản phẩm phải có từ 1 đến 30 ký tự",
        "Đã thêm PNJ1001 ở vị trí 0", "Tìm thấy PNJ1020 | Đồng hồ nữ ở vị trí 5",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.", "Kho có 9 sản phẩm. Tạm biệt!",
    ])


CHECKS = [
    ("Tra mã: đầu, cuối, giữa, không có, rỗng, số lần xét", check_find),
    ("Vị trí chèn, thêm sản phẩm giữ đúng thứ tự, thông báo lỗi", check_insert_add),
    ("20.000 lần tra trên 9.000 mã trong 2 giây", check_big),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    'PNJ1017',
    '2',
    'pnj1003',
    '2',
    'PNJ1020',
    '2',
    'PNJ10',
    '3',
    'PNJ1020',
    'Đồng hồ nữ',
    '3',
    'pnj1008',
    'Nhẫn bạc',
    '3',
    'PNJ1040',
    '',
    '3',
    'PNJ1001',
    'Kiềng vàng',
    '2',
    'PNJ1020',
    '9',
    '4',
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
