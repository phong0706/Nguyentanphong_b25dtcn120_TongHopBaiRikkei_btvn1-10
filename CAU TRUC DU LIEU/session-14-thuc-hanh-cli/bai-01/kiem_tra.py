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
from the_thanh_vien import make_members, find_member, register, add_points, redeem, cancel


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


def check_find_register():
    m = make_members()
    assert find_member(m, "0912 345 678") == 120 and find_member(m, "0912.345.678") == 120
    raises(ValueError, "Không có thành viên 0999999999", lambda: find_member(m, "0999999999"))
    for bad in ("091234567", "09123456789", "1912345678", "09123x5678", ""):
        raises(ValueError, "Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0", lambda: find_member(m, bad))
    assert register(m, " 0977 888 999 ") == "0977888999" and m["0977888999"] == 0 and len(m) == 5
    raises(ValueError, "Số điện thoại đã là thành viên", lambda: register(m, "0912345678"))
    assert len(m) == 5


def check_points():
    m = make_members()
    assert add_points(m, "0987654321", "125900") == (125, 160)
    assert add_points(m, "0901112223", " 1000 ") == (1, 1)
    for bad in ("999", "-5000", "12.5", "abc", ""):
        raises(ValueError, "Số tiền phải là số nguyên từ 1000 trở lên", lambda: add_points(m, "0901112223", bad))
    raises(ValueError, "Không có thành viên 0999999999", lambda: add_points(m, "0999999999", "5000"))
    assert redeem(m, "0933444555", "80") == 400
    raises(ValueError, "Không đủ điểm (hiện có 400)", lambda: redeem(m, "0933444555", "401"))
    for bad in ("0", "-1", "x"):
        raises(ValueError, "Số điểm đổi phải là số nguyên dương", lambda: redeem(m, "0933444555", bad))
    assert m["0933444555"] == 400


def check_cancel_and_speed():
    m = make_members()
    assert cancel(m, "0912 345 678") == 120 and "0912345678" not in m
    raises(ValueError, "Không có thành viên 0912345678", lambda: cancel(m, "0912345678"))
    big = {"09%08d" % i: i % 500 for i in range(200000)}
    total = run_limited(lambda: sum(find_member(big, "09%08d" % i) for i in range(0, 200000, 2)), 2,
                        "100.000 lần tra trên 200.000 thành viên phải xong trong 2 giây")
    assert total == sum(i % 500 for i in range(0, 200000, 2))
    for name in ("find_member", "register"):
        import the_thanh_vien
        src = body_of(getattr(the_thanh_vien, name))
        assert "for " not in src, name + ": không duyệt cả danh sách thành viên"


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        "Thành viên 0912345678: 120 điểm", "Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0",
        "Đã đăng ký 0977888999, điểm: 0", "Lỗi: Số điện thoại đã là thành viên",
        "Cộng 125 điểm. Tổng: 125 điểm", "Lỗi: Số tiền phải là số nguyên từ 1000 trở lên",
        "Lỗi: Không đủ điểm (hiện có 125)", "Đổi điểm thành công. Còn lại: 25 điểm",
        "Đã hủy thẻ 0901112223 (0 điểm bị hủy)", "Lỗi: Không có thành viên 0901112223",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.", "Đang có 4 thành viên. Tạm biệt!",
    ])


CHECKS = [
    ("Tra, đăng ký, kiểm tra số điện thoại", check_find_register),
    ("Tích điểm, đổi điểm, thông báo lỗi", check_points),
    ("Hủy thẻ; tra 100.000 lần không duyệt danh sách", check_cancel_and_speed),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '0912 345 678',
    '1',
    '091234567',
    '2',
    '0977.888.999',
    '2',
    '0912345678',
    '3',
    '0977888999',
    '125900',
    '3',
    '0977888999',
    '999',
    '4',
    '0977888999',
    '200',
    '4',
    '0977888999',
    '100',
    '5',
    '0901112223',
    '1',
    '0901112223',
    '7',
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
