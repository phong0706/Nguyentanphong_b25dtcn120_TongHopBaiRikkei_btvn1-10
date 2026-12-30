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
import buu_gui
from buu_gui import Tracker, make_codes, check_code, benchmark


def check_lookup():
    t = Tracker(make_codes())
    for c in make_codes():
        assert t.has_list(c) and t.has_set(c)
    for c in ("EE100200300VN", "EE100200999VN", "EE100200400VN", "EE000000000VN"):
        assert not t.has_list(c) and not t.has_set(c)
    e = Tracker()
    assert not e.has_list("EE100200301VN") and e.codes == []
    assert check_code(" ee100200301vn ") == "EE100200301VN"
    for bad in ("EE10020030VN", "EA100200301VN", "EE100200301US", "EE1002003a1VN", ""):
        raises(ValueError, "Số hiệu phải có dạng EE, 9 chữ số, VN", lambda: check_code(bad))
    src = body_of(Tracker.has_list)
    assert " in " not in src and "for " not in src, "has_list phải tìm nhị phân, không dùng in, không vòng lặp"


def check_add_deliver():
    t = Tracker(make_codes())
    assert t.add("ee100200400vn") == ("EE100200400VN", 4)
    assert t.add("EE100200001VN") == ("EE100200001VN", 0) and t.add("EE100200999VN") == ("EE100200999VN", 10)
    raises(ValueError, "Số hiệu đã có: EE100200315VN", lambda: t.add("EE100200315VN"))
    assert t.deliver("EE100200301VN") == "EE100200301VN" and not t.has_list("EE100200301VN") and not t.has_set("EE100200301VN")
    assert t.deliver("EE100200999VN") == "EE100200999VN"
    raises(ValueError, "Không có số hiệu: EE100200301VN", lambda: t.deliver("EE100200301VN"))
    raises(ValueError, "Không có số hiệu: EE999999999VN", lambda: t.deliver("EE999999999VN"))
    assert t.codes == sorted(t.code_set) and len(t.codes) == 9, "list và set phải luôn khớp"
    assert t.batch("EE100200315VN, ee100200316vn  EE100200520VN") == (["EE100200315VN", "EE100200520VN"], ["EE100200316VN"])
    raises(ValueError, "Chưa nhập số hiệu nào", lambda: t.batch(" , "))
    raises(ValueError, "Số hiệu phải có dạng EE, 9 chữ số, VN", lambda: t.batch("EE100200315VN EE1"))


def check_big_bench():
    rng = random.Random(6)
    t = Tracker("EE%09dVN" % k for k in rng.sample(range(10 ** 9), 300000))
    qs = ["EE%09dVN" % rng.randrange(10 ** 9) for _ in range(30000)] + t.codes[:: 10]
    res = run_limited(lambda: [t.has_list(q) for q in qs], 2, "60.000 lần tra trên 300.000 số hiệu phải xong trong 2 giây")
    assert res == [q in t.code_set for q in qs]
    table = benchmark((20000, 40000), 2000)
    assert len(table) == 2 and table[1][3] < table[1][4], "bảng đo: list phải tốn ít bộ nhớ hơn set"


def check_cli():
    out = run_cli(120)
    appear_in_order(out, [
        "0. EE100200301VN", "7. EE100200520VN", "Đã nhận EE100200400VN ở vị trí 4", "Lỗi: Số hiệu đã có: EE100200315VN",
        "Lỗi: Số hiệu phải có dạng EE, 9 chữ số, VN", "Đã phát EE100200301VN", "Lỗi: Không có số hiệu: EE100200301VN",
        "Có 2/3 số hiệu trong kho", "Không có: EE100200301VN", "Lỗi: Chưa nhập số hiệu nào",
        "n | list nhị phân (ms) | set (ms) | list (KB) | set (KB)", "400000 |",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.", "Kho còn 8 bưu gửi. Tạm biệt!",
    ])


CHECKS = [
    ("Tra bằng list nhị phân và set: có, không có, hai đầu, kho rỗng", check_lookup),
    ("Nhận, phát xong, kiểm tra hàng loạt; list và set luôn khớp", check_add_deliver),
    ("60.000 lần tra trên 300.000 số hiệu; bảng đo thời gian và bộ nhớ", check_big_bench),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    'ee100200400vn',
    '2',
    'EE100200315VN',
    '2',
    'EE10020031VN',
    '3',
    'EE100200301VN',
    '3',
    'EE100200301VN',
    '4',
    'EE100200315VN, EE100200301VN EE100200520VN',
    '4',
    ' ,',
    '5',
    '9',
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
