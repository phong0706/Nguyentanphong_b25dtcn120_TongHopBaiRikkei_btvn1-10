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

import random
import lich_hen
from lich_hen import ScheduleV1, ScheduleV2, switch, make_schedule, benchmark


def check_both_basic():
    for kind in (ScheduleV1, ScheduleV2):
        s = make_schedule(kind)
        assert s.snapshot() == [("07:45", "VM1002"), ("08:30", "VM1001"), ("08:30", "VM1004"), ("10:15", "VM1003")], kind.__name__
        assert s.add("vm1005", " 07:00 ") == 1 and s.add("VM1006", "17:00") == 6 and s.add("VM1007", "08:30") == 5
        raises(ValueError, "Mã hẹn đã có: VM1001", lambda: s.add("vm1001", "09:00"))
        raises(ValueError, "Mã hẹn phải có dạng VM và 4 chữ số", lambda: s.add("VN1008", "09:00"))
        raises(ValueError, "Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00", lambda: s.add("VM1008", "17:01"))
        assert s.pop_next() == ("07:00", "VM1005") and len(s.snapshot()) == 6


def check_same_results():
    rng = random.Random(70)
    for _ in range(100):
        a, b = ScheduleV1(), ScheduleV2()
        for k in range(rng.randint(0, 15)):
            code, time = "VM%04d" % rng.randint(0, 20), "%02d:%02d" % (rng.randint(6, 17), rng.choice([0, 30, 61]))
            ra = rb = None
            try:
                ra = a.add(code, time)
            except ValueError as e:
                ra = str(e)
            try:
                rb = b.add(code, time)
            except ValueError as e:
                rb = str(e)
            assert ra == rb
        assert a.snapshot() == b.snapshot()
    empty = ScheduleV2()
    raises(ValueError, "Không còn lịch hẹn", empty.pop_next)


def check_switch():
    s = make_schedule(ScheduleV1)
    s.pop_next()
    t = switch(s, "2")
    assert isinstance(t, ScheduleV2) and t.snapshot() == s.snapshot()
    raises(ValueError, "Mã hẹn đã có: VM1003", lambda: t.add("VM1003", "09:00"))
    raises(ValueError, "Giải pháp phải là 1 hoặc 2", lambda: switch(t, "3"))


def check_v2_fast():
    def fill():
        s = ScheduleV2()
        rng = random.Random(8)
        for k in range(5000):
            s.add("VM%04d" % k, "%02d:%02d" % (rng.randint(7, 16), rng.randint(0, 59)))
        return s
    s = run_limited(fill, 2, "giải pháp 2: 5.000 lần thêm phải xong trong 2 giây")
    snap = s.snapshot()
    assert all(snap[k] <= snap[k + 1] for k in range(len(snap) - 1))
    src = body_of(ScheduleV2.add)
    assert "sorted(" not in src and ".sort(" not in src
    rows = benchmark((100, 200))
    assert len(rows) == 2 and rows[1][1] > rows[1][2]


def check_cli():
    out = run_cli(120)
    appear_in_order(out, [
        "1. 07:45 | VM1002", "3. 08:30 | VM1004", "Đã thêm, đứng thứ 1 trong lịch", "Lỗi: Mã hẹn đã có: VM1001",
        "Lỗi: Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00", "Đang dùng giải pháp 1", "Đã thêm, đứng thứ 5 trong lịch",
        "Mời bệnh nhân VM1005 (hẹn 07:00)", "Lỗi: Giải pháp phải là 1 hoặc 2", "n | giải pháp 1 (ms) | giải pháp 2 (ms)",
        "400 |", "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.", "Tạm biệt!",
    ])


CHECKS = [
    ("Hai giải pháp: thêm, lỗi, gọi bệnh nhân", check_both_basic),
    ("Hai giải pháp cùng kết quả trên 100 chuỗi ngẫu nhiên", check_same_results),
    ("Đổi giải pháp giữ dữ liệu", check_switch),
    ("Giải pháp 2: 5.000 lịch hẹn trong 2 giây", check_v2_fast),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    'vm1005',
    '07:00',
    '2',
    'VM1001',
    '09:00',
    '2',
    'VM1006',
    '17:30',
    '4',
    '1',
    '2',
    'VM1007',
    '09:00',
    '3',
    '4',
    '3',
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
