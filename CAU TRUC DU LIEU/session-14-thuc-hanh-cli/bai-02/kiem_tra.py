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
import ban_hang
from ban_hang import make_menu, sell, shift_report, best_sellers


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


def check_sell():
    menu, sales = make_menu(), {}
    assert sell(menu, sales, " ts01 ", "2") == ("Trà sữa Phúc Long", 2)
    assert sell(menu, sales, "TS01", "3") == ("Trà sữa Phúc Long", 5) and sales == {"TS01": 5}
    raises(ValueError, "Không có món XX99", lambda: sell(menu, sales, "xx99", "1"))
    for bad in ("0", "21", "-1", "2.5", "", "hai"):
        raises(ValueError, "Số ly phải từ 1 đến 20", lambda: sell(menu, sales, "TD02", bad))
    assert sales == {"TS01": 5}


def check_report():
    menu, sales = make_menu(), {}
    assert shift_report(menu, sales) == ["Tổng doanh thu: 0đ"]
    sell(menu, sales, "MT05", "1"); sell(menu, sales, "TD02", "4"); sell(menu, sales, "TS01", "4")
    assert shift_report(menu, sales) == ["Trà sữa Phúc Long: 4 ly, 220.000đ", "Trà đào: 4 ly, 200.000đ",
                                         "Matcha đá xay: 1 ly, 65.000đ", "Tổng doanh thu: 485.000đ"]
    assert best_sellers(menu, sales) == (["Trà sữa Phúc Long", "Trà đào"], 4)
    raises(ValueError, "Ca này chưa bán món nào", lambda: best_sellers(menu, {}))


def check_speed():
    menu, sales = make_menu(), {}
    codes = list(menu)
    run_limited(lambda: [sell(menu, sales, codes[i % 5], "1") for i in range(100000)], 2, "100.000 lần bán phải xong trong 2 giây")
    assert sum(sales.values()) == 100000
    assert "for " not in body_of(sell), "sell: không duyệt thực đơn hay danh sách đã bán"


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        "TS01 | Trà sữa Phúc Long | 55.000đ", "Lỗi: Ca này chưa bán món nào", "Đã bán Trà đào. Trong ca: 3 ly",
        "Lỗi: Không có món XX99", "Lỗi: Số ly phải từ 1 đến 20", "Đã bán Cà phê sữa. Trong ca: 3 ly",
        "Đã bán Trà đào. Trong ca: 4 ly", "Trà đào: 4 ly, 200.000đ", "Cà phê sữa: 3 ly, 135.000đ", "Tổng doanh thu: 335.000đ",
        "Bán chạy nhất: Trà đào (4 ly)", "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", "Đã chốt ca. Tạm biệt!",
    ])


CHECKS = [
    ("Bán món, mã và số ly sai", check_sell),
    ("Thống kê ca, món bán chạy nhất", check_report),
    ("100.000 lần bán không duyệt danh sách", check_speed),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '4',
    '2',
    'td02',
    '3',
    '2',
    'XX99',
    '1',
    '2',
    'CF03',
    '25',
    '2',
    'CF03',
    '3',
    '2',
    'TD02',
    '1',
    '3',
    '4',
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
