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

import copy
import random
import bang_ke
from bang_ke import make_offices, add_parcel, merge_two, merge_all, in_window


def check_add():
    offices = make_offices()
    assert add_parcel(offices, " 2 ", "vp1009", "09:00") == ("VP1009", "Hà Đông")
    assert offices[1][1][-1] == ("09:00", "VP1009")
    for bad in ("0", "4", "x", ""):
        raises(ValueError, "Bưu cục phải từ 1 đến 3", lambda: add_parcel(offices, bad, "VP2000", "12:00"))
    raises(ValueError, "Mã bưu phẩm phải có dạng VP và 4 chữ số", lambda: add_parcel(offices, "1", "VT2000", "12:00"))
    raises(ValueError, "Mã bưu phẩm đã có: VP1008", lambda: add_parcel(offices, "1", "vp1008", "12:00"))
    raises(ValueError, "Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (11:30)",
           lambda: add_parcel(offices, "3", "VP2000", "11:00"))
    raises(ValueError, "Giờ phải có dạng HH:MM từ 06:00 đến 21:00", lambda: add_parcel(offices, "3", "VP2000", "21:30"))
    raises(ValueError, "Bưu cục phải từ 1 đến 3", lambda: add_parcel(offices, "9", "bad", "99:99"))


def check_merge():
    offices = make_offices()
    snapshot = copy.deepcopy(offices)
    rows, count = merge_all(offices)
    assert [c for _, c in rows] == ["VP1003", "VP1001", "VP1002", "VP1004", "VP1006", "VP1005", "VP1007", "VP1008"]
    assert count == 11, f"số phép so sánh {count}, cần 11"
    assert offices == snapshot, "không được sửa dữ liệu bưu cục"
    one = [("Cầu Giấy", [("07:00", "VP0001")])]
    out = merge_all(one)[0]
    assert out == one[0][1] and out is not one[0][1], "một bưu cục: trả list mới"
    assert merge_all([]) == ([], 0) and merge_all([("A", []), ("B", [])]) == ([], 0)
    assert merge_two([("08:00", "VP0002")], [("08:00", "VP0001")]) == ([("08:00", "VP0002"), ("08:00", "VP0001")], 1)
    no_builtin_sort(bang_ke)


def check_window_big():
    offices = make_offices()
    assert [c for _, c in in_window(offices, "07:10", "08:40")] == ["VP1001", "VP1002", "VP1004", "VP1006"]
    assert in_window(offices, "12:00", "21:00") == []
    raises(ValueError, "Giờ bắt đầu không được muộn hơn giờ kết thúc", lambda: in_window(offices, "10:00", "09:00"))
    rng = random.Random(4)
    big = [("BC%02d" % b, sorted(("%02d:%02d" % (rng.randint(6, 20), rng.randint(0, 59)), "VP%02d%04d" % (b, k))
                                 for k in range(2000))) for b in range(20)]
    rows, count = run_limited(lambda: merge_all(big), 3, "20 bưu cục, 40.000 bưu phẩm phải trộn xong trong 3 giây")
    assert [t for t, _ in rows] == sorted(t for _, p in big for t, _ in p)


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        "1. Cầu Giấy: 3 bưu phẩm", "3. Long Biên: 3 bưu phẩm", "Đã nhận VP1009 tại bưu cục Hà Đông",
        "Lỗi: Mã bưu phẩm đã có: VP1001", "Lỗi: Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (11:30)",
        "Lỗi: Bưu cục phải từ 1 đến 3", "1. 06:55 | VP1003", "8. 10:05 | VP1007", "9. 11:30 | VP1008",
        "Tổng 9 bưu phẩm, 13 phép so sánh", "1. 07:10 | VP1001", "Lỗi: Giờ bắt đầu không được muộn hơn giờ kết thúc",
        "Không có bưu phẩm trong khung giờ này", "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", "Tạm biệt!",
    ])


CHECKS = [
    ("Nhận bưu phẩm: thứ tự kiểm tra, giữ bưu cục đã xếp", check_add),
    ("Trộn lần lượt: thứ tự, cùng giờ, số phép so sánh, không sửa dữ liệu", check_merge),
    ("Khung giờ; 20 bưu cục 40.000 bưu phẩm", check_window_big),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    '2',
    'vp1009',
    '09:30',
    '2',
    '1',
    'VP1001',
    '12:00',
    '2',
    '3',
    'VP1010',
    '11:00',
    '2',
    '5',
    'VP1010',
    '12:00',
    '3',
    '4',
    '07:10',
    '07:10',
    '4',
    '10:00',
    '09:00',
    '4',
    '12:00',
    '20:00',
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
