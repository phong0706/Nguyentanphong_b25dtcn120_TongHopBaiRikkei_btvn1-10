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
import lich_kham
from lich_kham import make_visits, check_doctor, check_patient, first_position, after_last, visits_of, add_visit


def check_positions():
    run_limited(_check_positions, 10, "vòng lặp không dừng: kiểm tra cách cập nhật lo, hi")


def _check_positions():
    v = make_visits()
    copy = list(v)
    want = {"BS101": (0, 2), "BS104": (2, 5), "BS108": (5, 6), "BS112": (6, 8), "BS100": (0, 0), "BS105": (5, 5), "BS120": (8, 8)}
    for d, (s, e) in want.items():
        assert (first_position(v, d), after_last(v, d)) == (s, e), f"{d}: cần ({s}, {e})"
    assert first_position([], "BS101") == 0 and after_last([], "BS101") == 0
    same = [("BS104", "08:00", "BN0001")] * 5
    assert first_position(same, "BS104") == 0 and after_last(same, "BS104") == 5
    assert visits_of(v, "BS104") == (2, v[2:5]) and visits_of(v, "BS105") == (5, [])
    assert v == copy, "không được sửa lịch"
    no_bisect(lich_kham)


def check_add():
    run_limited(_check_add, 10, "vòng lặp không dừng: kiểm tra cách cập nhật lo, hi")


def _check_add():
    v = make_visits()
    assert check_doctor(" bs104 ") == "BS104" and check_patient("bn2010") == "BN2010"
    for bad in ("BS10", "BX104", "BS1a4", ""):
        raises(ValueError, "Mã bác sĩ phải có dạng BS và 3 chữ số", lambda: check_doctor(bad))
    raises(ValueError, "Mã bệnh nhân phải có dạng BN và 4 chữ số", lambda: check_patient("BN201"))
    assert add_visit(v, "bs104", "09:15", "bn2010") == 3 and v[3] == ("BS104", "09:15", "BN2010")
    assert add_visit(v, "BS104", "16:00", "BN2011") == 6
    assert add_visit(v, "BS104", "07:00", "BN2012") == 2
    assert add_visit(v, "BS110", "08:00", "BN2013") == 9
    assert add_visit(v, "BS100", "10:00", "BN2014") == 0
    assert add_visit(v, "BS199", "10:00", "BN2015") == len(v) - 1
    assert v == sorted(v), "lịch phải luôn xếp theo (mã bác sĩ, giờ)"
    n0 = len(v)
    raises(ValueError, "Bác sĩ BS104 đã có lịch lúc 10:00", lambda: add_visit(v, "BS104", "10:00", "BN2016"))
    raises(ValueError, "Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00", lambda: add_visit(v, "BS104", "18:00", "BN2016"))
    assert len(v) == n0, "lỗi thì không được thêm"
    empty = []
    assert add_visit(empty, "BS101", "08:00", "BN0001") == 0


def check_big():
    rng = random.Random(20)
    v = sorted(("BS%03d" % rng.randrange(0, 1000, 2), "%02d:%02d" % (rng.randint(7, 16), rng.randint(0, 59)), "BN%04d" % k)
               for k in range(200000))
    count = {}
    for d, _, _ in v:
        count[d] = count.get(d, 0) + 1
    qs = ["BS%03d" % rng.randrange(1000) for _ in range(20000)]
    res = run_limited(lambda: [(first_position(v, q), after_last(v, q)) for q in qs], 2,
                      "20.000 lần tra trên 200.000 lượt khám phải xong trong 2 giây")
    for q, (s, e) in zip(qs, res):
        assert e - s == count.get(q, 0) and (s == len(v) or v[s][0] >= q) and (s == 0 or v[s - 1][0] < q)


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        "0. BS101 | 08:00 | BN2001", "7. BS112 | 13:30 | BN2008",
        "2. BS104 | 08:30 | BN2002", "4. BS104 | 14:00 | BN2009", "BS104: 3 lượt khám, từ vị trí 2 đến 4",
        "BS101: 2 lượt khám, từ vị trí 0 đến 1", "BS105: chưa có lượt khám (vị trí chèn 5)",
        "Lỗi: Mã bác sĩ phải có dạng BS và 3 chữ số", "Đã thêm BS104 lúc 09:15 ở vị trí 3",
        "Lỗi: Bác sĩ BS104 đã có lịch lúc 10:00", "Lỗi: Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00",
        "Lỗi: Mã bệnh nhân phải có dạng BN và 4 chữ số", "BS104: 4 lượt khám, từ vị trí 2 đến 5",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.", "Lịch có 9 lượt khám. Tạm biệt!",
    ])


CHECKS = [
    ("Vị trí đầu, vị trí sau cuối: bác sĩ đầu, cuối, chưa có, lịch rỗng", check_positions),
    ("Thêm lượt khám đúng chỗ, trùng giờ, thông báo lỗi", check_add),
    ("20.000 lần tra trên 200.000 lượt khám trong 2 giây", check_big),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    'BS104',
    '2',
    'bs101',
    '2',
    'BS105',
    '2',
    'B104',
    '3',
    'BS104',
    '09:15',
    'BN2010',
    '3',
    'BS104',
    '10:00',
    'BN2011',
    '3',
    'BS112',
    '18:00',
    'BN2012',
    '3',
    'BS112',
    '12:00',
    'BN201',
    '2',
    'BS104',
    '9',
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
