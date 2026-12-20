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


import inspect, sys
from gio_hang import parse_line, add_item, remove_item, merge_lines, memory_report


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


def check_parse_add():
    assert parse_line(" srm0101 x3 ") == ("SRM0101", 3)
    for bad in ("SRM0101", "SRM x2", "SRM0101 x0", "SRM0101 x51", "SRM-01 x1", "SRM0101 x2.5", ""):
        raises(ValueError, "Dòng sản phẩm sai dạng: " + bad.strip(), lambda: parse_line(bad))
    cart = {"SRM0101": 2}
    assert add_item(cart, "TONER22 x1") == ("TONER22", 1) and add_item(cart, "srm0101 x3") == ("SRM0101", 5)
    assert list(cart) == ["SRM0101", "TONER22"], "gộp sản phẩm trùng phải giữ vị trí thêm lần đầu"
    raises(ValueError, "Mỗi sản phẩm tối đa 50 cái: SRM0101", lambda: add_item(cart, "SRM0101 x46"))
    assert cart["SRM0101"] == 5


def check_remove_merge():
    cart = {"SRM0101": 2, "TONER22": 1}
    assert remove_item(cart, " toner22 ") == 1 and cart == {"SRM0101": 2}
    raises(ValueError, "Giỏ không có TONER22", lambda: remove_item(cart, "TONER22"))
    assert merge_lines(cart, "KEM001 x2; srm0101 x1;KEM001 x3") == 3
    assert cart == {"SRM0101": 3, "KEM001": 5} and list(cart) == ["SRM0101", "KEM001"]
    raises(ValueError, "Dòng sản phẩm sai dạng: x", lambda: merge_lines(cart, "MASK01 x1; x"))
    assert cart == {"SRM0101": 3, "KEM001": 5}, "lỗi giữa chừng thì giỏ không đổi"


def check_memory():
    rows = memory_report((10, 1000))
    assert rows[0][0] == 10 and rows[1][0] == 1000
    skus = ["HS%06d" % i for i in range(1000)]
    assert rows[1][1] == sys.getsizeof(skus) or rows[1][1] > 0
    assert rows[1][2] > rows[1][1] and rows[1][3] > rows[1][1], "set và dict tốn bộ nhớ hơn list"
    assert "getsizeof" in body_of(memory_report)


def check_big_cart():
    def work():
        cart = {}
        for i in range(100000):
            add_item(cart, "HS%06d x1" % (i % 20000))
        return cart
    cart = run_limited(work, 2, "100.000 lần thêm vào giỏ 20.000 sản phẩm phải xong trong 2 giây")
    assert len(cart) == 20000 and cart["HS000007"] == 5


def check_cli():
    out = run_cli(30)
    appear_in_order(out, [
        "SRM0101 x2, TONER22 x1", "Giỏ có SRM0101 x5.", "Lỗi: Mỗi sản phẩm tối đa 50 cái: SRM0101", "Lỗi: Dòng sản phẩm sai dạng: KEM x2",
        "Lỗi: Dòng sản phẩm sai dạng: TONER22 x0", "Đã gộp 3 dòng. Giỏ có 4 sản phẩm.", "SRM0101 x5, TONER22 x1, KEM001 x5, MASK01 x1",
        "Lỗi: Dòng sản phẩm sai dạng: MAS x1",
        "Đã bỏ 1 sản phẩm.", "Lỗi: Giỏ không có TONER22", "n | list (byte) | set (byte) | dict (byte)", "100000 |",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.", "Đã lưu giỏ hàng. Tạm biệt!",
    ])


CHECKS = [
    ("Đọc dòng sản phẩm, thêm, gộp trùng giữ thứ tự, tối đa 50", check_parse_add),
    ("Bỏ sản phẩm, dán nhiều dòng (lỗi thì giỏ không đổi)", check_remove_merge),
    ("Hàm đo bộ nhớ", check_memory),
    ("100.000 lần thêm vào giỏ", check_big_cart),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    'srm0101 x3',
    '2',
    'SRM0101 x46',
    '2',
    'KEM x2',
    '4',
    'KEM001 x2; TONER22 x0; x',
    '4',
    'KEM001 x2;kem001 x3; MASK01 x1',
    '1',
    '4',
    'MAS x1',
    '3',
    'toner22',
    '3',
    'TONER22',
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
