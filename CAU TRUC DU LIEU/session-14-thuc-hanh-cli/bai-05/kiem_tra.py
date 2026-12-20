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
import danh_sach_den as m
from danh_sach_den import make_blacklist, normalize_account, build_index, check_transfer, add_to_blacklist, screen_batch, bench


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


def check_normalize_index():
    assert normalize_account(" 1903 5566 7788 ") == "190355667788" and normalize_account("108-869-123-456") == "108869123456"
    for bad in ("12345678", "123456789012345", "1903a5566", "", "--"):
        raises(ValueError, "Số tài khoản phải gồm 9 đến 14 chữ số", lambda: normalize_account(bad))
    index = build_index(make_blacklist())
    assert isinstance(index, set) and len(index) == 6 and "970412345678" in index


def check_transfer_add():
    index = build_index(make_blacklist())
    assert check_transfer(index, "9704-1234-5678", "500000") == "CHẶN: tài khoản 970412345678 nằm trong danh sách cảnh báo"
    assert check_transfer(index, "0071000123457", " 1250000 ") == "Cho phép chuyển 1.250.000đ tới 0071000123457"
    for bad in ("9999", "-50000", "10000.5", "abc", ""):
        raises(ValueError, "Số tiền phải là số nguyên từ 10000 trở lên", lambda: check_transfer(index, "0071000123457", bad))
    assert add_to_blacklist(index, "0071 0001 23457") == "0071000123457" and len(index) == 7
    raises(ValueError, "Tài khoản đã có trong danh sách cảnh báo", lambda: add_to_blacklist(index, "0071000123457"))
    assert check_transfer(index, "0071000123457", "20000").startswith("CHẶN")


def check_batch():
    index = build_index(make_blacklist())
    assert screen_batch(index, "123456789, 0071000123456,555566667777") == (2, 3, ["123456789", "0071000123456"])
    assert screen_batch(index, "555566667777") == (0, 1, [])
    raises(ValueError, "Số tài khoản phải gồm 9 đến 14 chữ số", lambda: screen_batch(index, "123456789,,0071000123456"))
    big = build_index(str(100000000 + i) for i in range(200000))
    text = ",".join(str(100000000 + i * 3) for i in range(100000))
    blocked, total, _ = run_limited(lambda: screen_batch(big, text), 2, "lô 100.000 tài khoản trên danh sách 200.000 phải xong trong 2 giây")
    assert total == 100000 and blocked == 66667


def check_bench():
    rows = bench((2000, 4000, 8000), queries=500)
    assert [r[0] for r in rows] == [2000, 4000, 8000] and all(len(r) == 3 for r in rows)
    assert rows[2][1] > 2 * rows[0][1], "thời gian list phải tăng rõ khi n tăng gấp 4"
    assert rows[2][2] < rows[2][1], "set phải nhanh hơn list"
    src = body_of(bench)
    assert "timeit" in src, "bench phải đo bằng timeit"


def check_cli():
    out = run_cli(60)
    appear_in_order(out, [
        "CHẶN: tài khoản 190355667788 nằm trong danh sách cảnh báo", "Cho phép chuyển 2.000.000đ tới 0071000123457",
        "Lỗi: Số tiền phải là số nguyên từ 10000 trở lên", "Lỗi: Số tài khoản phải gồm 9 đến 14 chữ số",
        "Đã thêm 0071000123457. Danh sách có 7 tài khoản.", "Lỗi: Tài khoản đã có trong danh sách cảnh báo",
        "Chặn 2/3: 123456789, 0071000123457", "n | list (ms) | set (ms)", "40000 |",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", "Đã đóng công cụ kiểm tra. Tạm biệt!",
    ])


CHECKS = [
    ("Chuẩn hóa số tài khoản, tạo set", check_normalize_index),
    ("Kiểm tra giao dịch, thêm tài khoản cảnh báo", check_transfer_add),
    ("Kiểm tra lô; lô 100.000 tài khoản", check_batch),
    ("Hàm đo list và set", check_bench),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '1903 5566 7788',
    '500000',
    '1',
    '0071000123457',
    '2000000',
    '1',
    '0071000123457',
    '5000',
    '1',
    '1903-5566',
    '100000',
    '2',
    '0071 0001 23457',
    '2',
    '0071000123457',
    '3',
    '123456789, 0071000123457,555566667777',
    '4',
    '8',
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
