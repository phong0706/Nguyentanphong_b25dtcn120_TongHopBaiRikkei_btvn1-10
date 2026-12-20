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
from don_thuoc import make_book, parse_items, add_order, orders_of, top_medicine, cancel_order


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


def check_parse():
    assert parse_items(" para x2,vitc X1 ") == [("PARA", 2), ("VITC", 1)]
    for bad in ("PARA", "PARA x0", "PARA x11", "P x1", "PARA x", "PA-RA x1", "PARA x2,,VITC x1"):
        try:
            parse_items(bad)
        except ValueError as error:
            assert str(error).startswith("Dòng thuốc sai dạng: "), str(error)
        else:
            raise AssertionError("phải báo lỗi với " + bad)
    raises(ValueError, "Thuốc lặp trong đơn: PARA", lambda: parse_items("PARA x1, VITC x1, para x2"))


def check_orders():
    book = make_book()
    assert orders_of(book, "0912 345 678") == ["DT0001", "DT0003"]
    assert add_order(book, "0987654321", "PARA x1") == "DT0004"
    assert orders_of(book, "0987654321") == ["DT0002", "DT0004"]
    raises(ValueError, "Khách 0900000000 chưa có đơn", lambda: orders_of(book, "0900000000"))
    raises(ValueError, "Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0", lambda: add_order(book, "12345", "PARA x1"))
    before = book["next"]
    try:
        add_order(book, "0912345678", "PARA x99")
    except ValueError:
        pass
    assert book["next"] == before, "đơn lỗi không được lấy mã đơn"


def check_top_cancel():
    book = make_book()
    assert top_medicine(book, "0912345678") == ("VITC", 4)
    add_order(book, "0911111111", "B1 x2, B2 x2")
    assert top_medicine(book, "0911111111") == ("B1", 2)
    assert cancel_order(book, " dt0003 ") == "0912345678"
    assert orders_of(book, "0912345678") == ["DT0001"] and top_medicine(book, "0912345678") == ("PARA", 2)
    raises(ValueError, "Không có đơn DT0003", lambda: cancel_order(book, "DT0003"))
    cancel_order(book, "DT0001")
    raises(ValueError, "Khách 0912345678 chưa có đơn", lambda: orders_of(book, "0912345678"))


def check_speed():
    book = {"orders": {}, "by_phone": {}, "next": 1}
    def work():
        for i in range(30000):
            add_order(book, "09%08d" % (i % 3000), "PARA x1, VITC x2")
        return sum(len(orders_of(book, "09%08d" % i)) for i in range(3000))
    assert run_limited(work, 3, "30.000 đơn và 3.000 lần tra phải xong trong 3 giây") == 30000
    assert "for " not in body_of(orders_of), "orders_of: không duyệt toàn bộ đơn"


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        "Các đơn: DT0001, DT0003", "Mua nhiều nhất: VITC (4)", "Lỗi: Thuốc lặp trong đơn: PARA",
        "Lỗi: Dòng thuốc sai dạng: AMOX 2", "Đã tạo đơn DT0004.", "Lỗi: Khách 0900000000 chưa có đơn", "Lựa chọn không hợp lệ.",
        "Đã hủy đơn của khách 0912345678.", "Lỗi: Không có đơn DT0009", "Các đơn: DT0003",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.", "Đang lưu 3 đơn. Tạm biệt!",
    ])


CHECKS = [
    ("Đọc dòng thuốc, lỗi dạng và thuốc lặp", check_parse),
    ("Tạo đơn, đơn của khách, mã đơn không nhảy khi lỗi", check_orders),
    ("Thuốc mua nhiều nhất, hủy đơn", check_top_cancel),
    ("30.000 đơn, tra theo khách không duyệt toàn bộ đơn", check_speed),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '2',
    '0912345678',
    '1',
    '2',
    '0912345678',
    '2',
    '1',
    '0987654321',
    'PARA x1, VITC x2, para x3',
    '1',
    '0987654321',
    'AMOX 2',
    '1',
    '0987 654 321',
    'AMOX x2',
    '2',
    '0900000000',
    '1',
    '2',
    '0912345678',
    '3',
    '3',
    'dt0001',
    '3',
    'DT0009',
    '2',
    '0912345678',
    '1',
    '5',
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
