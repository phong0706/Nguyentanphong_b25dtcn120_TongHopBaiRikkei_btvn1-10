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


import inspect, random
from ho_so_trung import make_claims, duplicates_slow, duplicates_fast, add_claim, workload, benchmark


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


def check_sample():
    c = make_claims()
    assert duplicates_fast(c) == [("HS0003", "HS0001"), ("HS0005", "HS0002"), ("HS0006", "HS0001")]
    assert duplicates_fast([]) == [] and duplicates_fast(c[:2]) == []


def check_same_as_old():
    rng = random.Random(10)
    for _ in range(300):
        claims = [("H%d" % i, rng.choice(["001", "002"]), rng.choice(["d1", "d2"]), rng.choice([1, 2, 3])) for i in range(rng.randint(0, 15))]
        assert duplicates_fast(claims) == duplicates_slow(claims)
    src = body_of(duplicates_fast)
    assert "duplicates_slow" not in src and "range(" not in src, "duplicates_fast: không gọi bản cũ, không so từng cặp"


def check_add():
    c = make_claims()
    assert add_claim(c, " 001203004567 ; 2026-11-05 ; 300000 ") == "HS0007" and c[-1] == ("HS0007", "001203004567", "2026-11-05", 300000)
    raises(ValueError, "Hồ sơ phải có dạng CCCD;ngày;số tiền", lambda: add_claim(c, "001203004567;2026-11-05"))
    for bad in ("00120300456", "0012030045678", "00120300456a"):
        raises(ValueError, "CCCD phải gồm 12 chữ số", lambda: add_claim(c, bad + ";2026-11-05;1000"))
    for bad in ("2026-13-01", "2026-11-32", "05/11/2026", "2026-1-5", "2026-11-0x"):
        raises(ValueError, "Ngày khám phải có dạng YYYY-MM-DD", lambda: add_claim(c, "001203004567;" + bad + ";1000"))
    for bad in ("0", "-5", "1.5"):
        raises(ValueError, "Số tiền phải là số nguyên dương", lambda: add_claim(c, "001203004567;2026-11-05;" + bad))
    assert len(c) == 7
    add_claim(c, "001203004567;2026-11-05;300000")
    assert duplicates_fast(c)[-1] == ("HS0008", "HS0007")


def check_fast():
    data = workload(300000)
    pairs = run_limited(lambda: duplicates_fast(data), 2, "300.000 hồ sơ phải xong trong 2 giây")
    assert len(pairs) == 30000 and pairs[0] == ("HS270000", "HS000000")


def check_cli():
    out = run_cli(60)
    appear_in_order(out, [
        "Đang có 6 hồ sơ.", "HS0003 trùng HS0001", "HS0005 trùng HS0002", "HS0006 trùng HS0001",
        "Lỗi: CCCD phải gồm 12 chữ số", "Lỗi: Ngày khám phải có dạng YYYY-MM-DD", "Đã nhận hồ sơ HS0007.",
        "Đã nhận hồ sơ HS0008.", "HS0008 trùng HS0004", "n | bản cũ (ms) | bản mới (ms)", "4000 |",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", "Đã chuyển danh sách cho bộ phận thẩm định. Tạm biệt!",
    ])


CHECKS = [
    ("Danh sách hồ sơ trùng trên dữ liệu mẫu", check_sample),
    ("Khớp bản cũ trên 300 bộ ngẫu nhiên; không so từng cặp", check_same_as_old),
    ("Nhận hồ sơ mới, kiểm tra dữ liệu", check_add),
    ("300.000 hồ sơ trong 2 giây", check_fast),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '3',
    '2',
    '00120300456;2026-11-03;1250000',
    '2',
    '001203004567;2026-11-31x;1250000',
    '2',
    '079204001234;2026-11-09;450000',
    '2',
    '001203004567;2026-11-03;1250000',
    '3',
    '4',
    'x',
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
