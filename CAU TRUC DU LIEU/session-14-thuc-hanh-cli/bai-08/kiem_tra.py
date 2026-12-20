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
import ton_kho
from ton_kho import StockV1, StockV2, make_store, parse, switch, workload, benchmark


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


def check_parse_ops():
    assert parse(" at-basic-m x5 ") == ("AT-BASIC-M", 5)
    for bad in ("AT x5", "AT-BASIC-M", "AT-BASIC-M x0", "AT-BASIC-M x10001", "AT BASIC x2", "AT_BASIC x2", ""):
        raises(ValueError, "Dòng hàng sai dạng: " + bad.strip(), lambda: parse(bad))
    for cls in (StockV1, StockV2):
        st = make_store(cls).stock
        assert st.qty("AK-GIO-XL") == 12 and st.size() == 6, cls.__name__
        assert st.take("AK-GIO-XL", 12) == 0 and st.add("AK-GIO-XL", 3) == 3
        raises(ValueError, "Không đủ hàng QJ-SHORT-M (còn 45)", lambda: st.take("QJ-SHORT-M", 46))
        raises(ValueError, "Không có mã XYZ", lambda: st.take("XYZ", 1))
        raises(ValueError, "Không có mã XYZ", lambda: st.qty("XYZ"))
        assert st.qty("QL-JOG-L") == 0 and st.qty("QJ-SHORT-M") == 45 and st.size() == 6


def check_same_results():
    rng = random.Random(8)
    for _ in range(200):
        s1, s2 = StockV1(), StockV2()
        for _ in range(40):
            sku, q = "S%d" % rng.randint(0, 15), rng.randint(1, 9)
            op = rng.choice(["add", "take", "qty"])
            r = []
            for s in (s1, s2):
                try:
                    r.append(getattr(s, op)(sku, q) if op != "qty" else s.qty(sku))
                except ValueError as e:
                    r.append(str(e))
            assert r[0] == r[1], (op, r)
        assert sorted(s1.pairs()) == sorted(s2.pairs()) and s1.size() == s2.size()


def check_switch_and_table():
    store = make_store(StockV1)
    store.stock.take("TAT-COTTON", 100)
    switch(store, StockV2)
    assert isinstance(store.stock, StockV2) and store.stock.qty("TAT-COTTON") == 200 and store.stock.size() == 6
    s = StockV2()
    for i in range(1000):
        s.add("SKU%04d" % i, 1)
    assert s.size() / s._capacity <= 0.75, "hệ số tải phải không quá 0,75"
    for name in ("__init__", "add", "take", "qty"):
        src = inspect.getsource(getattr(StockV2, name))
        assert "dict(" not in src and "{}" not in src and "set(" not in src, "StockV2 không dùng dict, set"


def check_v2_fast():
    run_limited(lambda: workload(StockV2, 100000), 3, "giải pháp 2 với 100.000 mã phải xong trong 3 giây")


def check_cli():
    out = run_cli(60)
    appear_in_order(out, [
        "AT-BASIC-M: tồn 120", "Lỗi: Không có mã AT-BASIC-S", "Đã nhập 30 AT-BASIC-S. Tồn: 30", "Lỗi: Dòng hàng sai dạng: AT x5",
        "Đã xuất 12 AK-GIO-XL. Tồn: 0", "Lỗi: Không đủ hàng AK-GIO-XL (còn 0)", "Đang dùng giải pháp 2, giữ 7 mã.", "AT-BASIC-S: tồn 30",
        "Lựa chọn không hợp lệ.", "n | giải pháp 1 (ms) | giải pháp 2 (ms)", "8000 |",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.", "Sổ tồn có 7 mã. Tạm biệt!",
    ])


CHECKS = [
    ("Đọc dòng hàng; nhập, xuất, tra (cả hai giải pháp)", check_parse_ops),
    ("Hai giải pháp cùng kết quả trên 200 bộ ngẫu nhiên", check_same_results),
    ("Đổi giải pháp; hệ số tải; không dùng dict, set", check_switch_and_table),
    ("Giải pháp 2: 100.000 mã trong 3 giây", check_v2_fast),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    'at-basic-m',
    '1',
    'AT-BASIC-S',
    '2',
    'at-basic-s x30',
    '2',
    'AT x5',
    '3',
    'AK-GIO-XL x12',
    '3',
    'AK-GIO-XL x1',
    '4',
    '2',
    '1',
    'AT-BASIC-S',
    '4',
    '3',
    '5',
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
