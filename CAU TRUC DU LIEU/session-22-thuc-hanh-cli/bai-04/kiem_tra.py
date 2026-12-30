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
from nhap_lo import make_stock, parse_batch, first_duplicate, import_batch, position_of


def brute_first(codes):
    for j in range(len(codes)):
        for i in range(j):
            if codes[i] == codes[j]:
                return i + 1, j + 1
    return None


def check_parse_dup():
    assert parse_batch(" ah000201 ,AH000202,, ah000201") == ["AH000201", "AH000202", "AH000201"]
    raises(ValueError, "Lô không có mã nào", lambda: parse_batch(" , "))
    raises(ValueError, "Mã đơn không hợp lệ: AH12", lambda: parse_batch("AH000201, AH12"))
    raises(ValueError, "Mã đơn không hợp lệ: BX000201", lambda: parse_batch("BX000201"))
    codes = ["AH000201", "AH000202", "AH000203", "AH000202", "AH000201"]
    copy = list(codes)
    assert first_duplicate(codes) == (2, 4), "lần lặp gặp đầu tiên là mã thứ 4 (lặp mã thứ 2), không phải mã thứ 5"
    assert codes == copy
    assert first_duplicate(["AH000201", "AH000201"]) == (1, 2) and first_duplicate(["AH000201"]) is None and first_duplicate([]) is None
    assert first_duplicate(["AH000201", "AH000202", "AH000201", "AH000201"]) == (1, 3), "mã lặp ba lần: báo lần lặp thứ nhất"
    rng = random.Random(22)
    for _ in range(300):
        cs = ["AH%06d" % rng.randint(1, 8) for _ in range(rng.randint(0, 9))]
        assert first_duplicate(cs) == brute_first(cs), cs


def check_import_find():
    stock = make_stock()
    known = set(stock)
    added, skipped = import_batch(stock, known, ["AH000201", "AH000105", "AH000202", "AH000201", "AH000202"])
    assert (added, skipped) == (2, ["AH000105", "AH000201", "AH000202"]), "bỏ mã đã có trong hệ thống và mã lặp trong chính lô"
    assert stock[-2:] == ["AH000201", "AH000202"] and len(stock) == 7 and known == set(stock)
    assert import_batch(stock, known, ["AH000201"]) == (0, ["AH000201"]) and len(stock) == 7
    assert import_batch(stock, known, []) == (0, [])
    positions = {code: k for k, code in enumerate(stock, 1)}
    assert position_of(positions, " ah000105 ") == 3 and position_of(positions, "AH000999") is None
    raises(ValueError, "Mã đơn không hợp lệ: 105", lambda: position_of(positions, "105"))
    no_scan(position_of, "index(")


def check_big():
    codes = ["AH%06d" % k for k in range(200000)]
    assert run_limited(lambda: first_duplicate(codes), 2, "lô 200.000 mã phải xong trong 2 giây: duyệt một lượt, tra bằng từ điển hoặc tập hợp") is None
    assert run_limited(lambda: first_duplicate(codes + ["AH000007"]), 2, "quá 2 giây") == (8, 200001)
    stock, known = [], set()
    res = run_limited(lambda: import_batch(stock, known, codes + codes[:50000]), 2, "nhập 250.000 mã phải xong trong 2 giây: không tra trong list")
    assert res[0] == 200000 and len(res[1]) == 50000 and len(stock) == 200000


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        '5. AH000112',
        'Có 5 mã',
        'Lô 3 mã: mã thứ 3 lặp lại mã thứ 1 (AH000201)',
        'Lô 2 mã: không có mã lặp',
        'Lỗi: Mã đơn không hợp lệ: AH12',
        'Đã nhập 2 mã, bỏ 2 mã trùng',
        'Mã bị bỏ: AH000105, AH000201',
        'Mã AH000202 ở vị trí 7',
        'Chưa có mã AH000999',
        'Lỗi: Lô không có mã nào',
        'Lỗi: Mã đơn không hợp lệ: 202',
        'Đã nhập 0 mã, bỏ 1 mã trùng',
        'Mã bị bỏ: AH000202',
        'Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.',
        'Hệ thống có 7 mã. Tạm biệt!',
    ])


CHECKS = [
    ("Tách lô, chuẩn hóa mã, lần lặp đầu tiên trong lô", check_parse_dup),
    ("Nhập lô bỏ mã trùng, tra vị trí một mã bằng từ điển", check_import_find),
    ("Lô 200.000 mã trong 2 giây", check_big),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    'AH000201, AH000202, ah000201',
    '2',
    'AH000301,AH000302',
    '2',
    'AH000201, AH12',
    '3',
    'AH000201, ah000105, AH000202, AH000201',
    '4',
    'ah000202',
    '4',
    'AH000999',
    '3',
    ',',
    '4',
    '202',
    '3',
    'AH000202',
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
