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

import han_dung
from han_dung import make_lots, check_date, add_lot, sort_by_expiry, next_to_sell, expired


def check_date_and_add():
    lots = make_lots()
    assert check_date(" 2027-01-10 ") == "2027-01-10"
    for bad in ("2027-1-10", "10/01/2027", "2027-13-01", "2027-00-10", "2027-01-32", "2019-05-05", "abcd-ef-gh", ""):
        raises(ValueError, "Ngày phải có dạng YYYY-MM-DD hợp lệ", lambda: check_date(bad))
    assert add_lot(lots, " l05 ", " Men tiêu hóa ", "2026-09-01") == "L05" and lots[-1] == ["L05", "Men tiêu hóa", "2026-09-01"]
    raises(ValueError, "Mã lô đã có: L02", lambda: add_lot(lots, "l02", "X", "2026-09-01"))
    raises(ValueError, "Mã lô không được để trống", lambda: add_lot(lots, "  ", "X", "2026-09-01"))
    raises(ValueError, "Tên thuốc không được để trống", lambda: add_lot(lots, "L09", " ", "2026-09-01"))
    assert len(lots) == 5


def check_sort():
    lots = make_lots()
    snapshot = [l[:] for l in lots]
    assert [l[0] for l in sort_by_expiry(lots)] == ["L04", "L02", "L03", "L01"]
    assert lots == snapshot
    same = [["L09", "A", "2026-01-01"], ["L07", "B", "2026-01-01"], ["L08", "C", "2025-12-31"]]
    assert [l[0] for l in sort_by_expiry(same)] == ["L08", "L07", "L09"]
    no_builtin_sort(han_dung)


def check_sell_expired():
    lots = make_lots()
    assert next_to_sell(lots) == ["L04", "Siro ho", "2026-08-05"] and len(lots) == 3
    assert [l[0] for l in expired(lots, "2027-01-10")] == ["L02"]
    assert expired(lots, "2026-01-01") == []
    raises(ValueError, "Ngày phải có dạng YYYY-MM-DD hợp lệ", lambda: expired(lots, "2027/01/10"))
    for _ in range(3):
        next_to_sell(lots)
    raises(ValueError, "Kho trống", lambda: next_to_sell(lots))


def check_big_near_sorted():
    lots = [["L%05d" % k, "T", "%04d-%02d-%02d" % (2026 + k // 360, k // 30 % 12 + 1, k % 30 + 1)] for k in range(3000)]
    lots.append(["L99999", "T", "2026-01-01"])
    out = run_limited(lambda: sort_by_expiry(lots), 1, "3.001 lô gần xếp theo hạn phải xếp xong trong 1 giây")
    assert out[1][0] == "L99999"


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        "L04 | Siro ho | 2026-08-05", "L01 | Paracetamol 500mg | 2027-03-15", "Đã nhập lô L05",
        "Lỗi: Mã lô đã có: L02", "Lỗi: Ngày phải có dạng YYYY-MM-DD hợp lệ",
        "Xuất lô L04 (Siro ho, hạn 2026-08-05)", "Xuất lô L05 (Men tiêu hóa, hạn 2026-09-01)",
        "L02 | Vitamin C | 2026-11-30", "Không có lô hết hạn",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", "Còn 3 lô trong kho. Tạm biệt!",
    ])


CHECKS = [
    ("Kiểm tra ngày, nhập lô", check_date_and_add),
    ("Xếp theo hạn dùng trên bản chép, cùng hạn theo mã", check_sort),
    ("Xuất hết hạn trước, lô đã hết hạn, kho trống", check_sell_expired),
    ("3.001 lô gần xếp xong trong 1 giây", check_big_near_sorted),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    'l05',
    'Men tiêu hóa',
    '2026-09-01',
    '2',
    'L02',
    'Vitamin C',
    '2027-05-01',
    '2',
    'L06',
    'Băng cá nhân',
    '2027-13-01',
    '3',
    '3',
    '4',
    '2026-12-01',
    '4',
    '2026-01-01',
    '7',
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
