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
from tim_ve import SearchV1, SearchV2, make_station, find_message, book_ticket, switch, workload, benchmark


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


def check_find_book():
    for cls in (SearchV1, SearchV2):
        st = make_station(cls)
        assert find_message(st, " hà nội", "SA PA ") == "Còn chỗ: VX101 (4 chỗ), VX104 (12 chỗ)", cls.__name__
        assert find_message(st, "Sa Pa", "Hải Phòng") == "Không có chuyến còn chỗ từ Sa Pa đến Hải Phòng"
        assert book_ticket(st, " vx101 ", "4") == ("VX101", 0)
        assert find_message(st, "Hà Nội", "Sa Pa") == "Còn chỗ: VX104 (12 chỗ)"
        raises(ValueError, "Chuyến VX106 chỉ còn 2 chỗ", lambda: book_ticket(st, "VX106", "3"))
        raises(ValueError, "Không có chuyến VX999", lambda: book_ticket(st, "VX999", "1"))
        for bad in ("0", "6", "-1", "hai", ""):
            raises(ValueError, "Số vé phải từ 1 đến 5", lambda: book_ticket(st, "VX104", bad))


def check_same_results():
    rng = random.Random(14)
    for _ in range(200):
        trips = [("T%d" % i, rng.choice(["A", "b ", "C"]), rng.choice(["X", "y"]), rng.randint(0, 6)) for i in range(rng.randint(0, 12))]
        s1, s2 = SearchV1(trips), SearchV2(trips)
        for _ in range(15):
            if rng.random() < 0.5:
                o, d = rng.choice(["a", "B", "c"]), rng.choice(["x", "Y"])
                assert s1.find(o, d) == s2.find(o, d)
            else:
                tid, q = "T%d" % rng.randint(0, 13), rng.randint(0, 6)
                r = []
                for s in (s1, s2):
                    try:
                        r.append(s.book(tid, q))
                    except ValueError as e:
                        r.append(str(e))
                assert r[0] == r[1], r
        assert s1.snapshot() == s2.snapshot()


def check_switch():
    st = make_station(SearchV1)
    book_ticket(st, "VX104", "5")
    switch(st, SearchV2)
    assert isinstance(st.search, SearchV2) and find_message(st, "Hà Nội", "Sa Pa") == "Còn chỗ: VX101 (4 chỗ), VX104 (7 chỗ)"
    switch(st, SearchV1)
    assert find_message(st, "Hà Nội", "Sa Pa") == "Còn chỗ: VX101 (4 chỗ), VX104 (7 chỗ)"


def check_v2_fast():
    run_limited(lambda: workload(SearchV2, 100000), 2, "giải pháp 2 với 100.000 chuyến phải xong trong 2 giây")
    for name in ("find", "book"):
        src = body_of(getattr(SearchV2, name))
        assert "self._trips" not in src and "for t in" not in src, "SearchV2." + name + ": không duyệt mọi chuyến"


def check_cli():
    out = run_cli(60)
    appear_in_order(out, [
        "Còn chỗ: VX101 (4 chỗ), VX104 (12 chỗ)", "Đã giữ chỗ trên VX101. Còn 2 chỗ.", "Lỗi: Chuyến VX101 chỉ còn 2 chỗ",
        "Lỗi: Số vé phải từ 1 đến 5", "Đang dùng giải pháp 2.", "Còn chỗ: VX101 (2 chỗ), VX104 (12 chỗ)",
        "Lỗi: Không có chuyến VX999", "Không có chuyến còn chỗ từ Hải Phòng đến Sa Pa", "Lựa chọn không hợp lệ.",
        "n | giải pháp 1 (ms) | giải pháp 2 (ms)", "8000 |", "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", "Đã đóng quầy bán vé. Tạm biệt!",
    ])


CHECKS = [
    ("Tìm chuyến, giữ chỗ, thông báo lỗi (cả hai giải pháp)", check_find_book),
    ("Hai giải pháp cùng kết quả trên 200 bộ ngẫu nhiên", check_same_results),
    ("Đổi giải pháp giữ nguyên số chỗ", check_switch),
    ("Giải pháp 2: 100.000 chuyến trong 2 giây, không duyệt mọi chuyến", check_v2_fast),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    'Hà Nội',
    'Sa Pa',
    '2',
    'vx101',
    '2',
    '2',
    'VX101',
    '3',
    '2',
    'VX104',
    '7',
    '3',
    '2',
    '1',
    'hà nội',
    'sa pa',
    '2',
    'VX999',
    '1',
    '1',
    'Hải Phòng',
    'Sa Pa',
    '3',
    '5',
    '4',
    '0',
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
