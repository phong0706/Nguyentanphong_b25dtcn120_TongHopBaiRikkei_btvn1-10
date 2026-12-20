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

import len_may_bay
from len_may_bay import make_passengers, parse_seat, group_rank, check_in, boarding_order, board


def check_parse_and_checkin():
    p = make_passengers()
    assert parse_seat(" 31f ") == (31, "F") and group_rank(" skyboss ") == 1
    for bad in ("0A", "41A", "12G", "A12", "12", ""):
        raises(ValueError, "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F", lambda: parse_seat(bad))
    raises(ValueError, "Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường", lambda: group_rank("VIP"))
    assert check_in(p, "vj1007", "thường", "25d") == "VJ1007" and p[-1] == ["VJ1007", "Thường", "25D"]
    raises(ValueError, "Hành khách đã check-in: VJ1002", lambda: check_in(p, "vj1002", "Thường", "30A"))
    raises(ValueError, "Ghế 31F đã có người", lambda: check_in(p, "VJ1008", "Thường", "31f"))
    raises(ValueError, "Mã vé phải có dạng VJ và 4 chữ số", lambda: check_in(p, "VN1008", "Thường", "30A"))
    assert len(p) == 7


def check_order():
    p = make_passengers()
    snapshot = [x[:] for x in p]
    assert [x[0] for x in boarding_order(p)] == ["VJ1004", "VJ1002", "VJ1006", "VJ1005", "VJ1003", "VJ1001"]
    assert p == snapshot
    no_builtin_sort(len_may_bay)


def check_board():
    p = make_passengers()
    assert board(p, "2") == ["VJ1004", "VJ1002"] and len(p) == 4
    for bad in ("0", "5", "x"):
        raises(ValueError, "Số khách phải từ 1 đến 4", lambda: board(p, bad))
    assert board(p, "4") == ["VJ1006", "VJ1005", "VJ1003", "VJ1001"] and p == []


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        "1. VJ1004 | Hỗ trợ đặc biệt | ghế 18B", "4. VJ1005 | Thường | ghế 31A", "6. VJ1001 | Thường | ghế 12C",
        "Đã check-in VJ1007", "Lỗi: Ghế 31F đã có người", "Lỗi: Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường",
        "Mời lên máy bay: VJ1004, VJ1002, VJ1006", "1. VJ1005 | Thường | ghế 31A", "3. VJ1007 | Thường | ghế 25D",
        "Lỗi: Số khách phải từ 1 đến 4", "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.", "Còn 4 khách chờ. Tạm biệt!",
    ])


CHECKS = [
    ("Ghế, nhóm, check-in", check_parse_and_checkin),
    ("Thứ tự lên máy bay trên bản chép", check_order),
    ("Mời k khách lên máy bay", check_board),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    'vj1007',
    'thường',
    '25d',
    '2',
    'VJ1008',
    'Thường',
    '31f',
    '2',
    'VJ1009',
    'VIP',
    '3A',
    '3',
    '3',
    '1',
    '3',
    '9',
    '6',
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
