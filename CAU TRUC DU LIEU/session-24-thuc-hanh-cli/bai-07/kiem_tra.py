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
from ngay_ky_luc import make_energy, records_v1, records_v2, choose, add_day, random_case, compare


def slow_reference(energy):
    return [k + 1 for k in range(len(energy)) if all(energy[j] < energy[k] for j in range(k))]


def check_records():
    e = make_energy()
    copy = list(e)
    for func in (records_v1, records_v2):
        assert func(e) == [1, 3, 6, 9], "dữ liệu mẫu: ngày 1, 3, 6, 9 (ngày 4 và ngày 8 chỉ BẰNG kỷ lục cũ)"
        assert func([]) == [] and func([0]) == [1] and func([7, 7, 7]) == [1] and func([5, 4, 3]) == [1] and func([1, 2, 3]) == [1, 2, 3]
        assert func([0, 0, 1]) == [1, 3], "ngày đầu có 0 kWh vẫn là kỷ lục"
    assert e == copy
    rng = random.Random(24)
    for _ in range(400):
        case = [rng.randint(0, 6) for _ in range(rng.randint(0, 10))]
        want = slow_reference(case)
        assert records_v1(list(case)) == want and records_v2(list(case)) == want, case
    src = body_of(records_v2)
    assert src.count("for ") == 1 and "while " not in src and "max(" not in src and "[:" not in src, "giải pháp 2 chỉ một vòng lặp, không gọi max trên từng đoạn"
    big = list(range(300000)) + [5] * 300000
    assert run_limited(lambda: len(records_v2(big)), 2, "600.000 ngày phải xong trong 2 giây") == 300000


def check_choose_add():
    assert choose("1") is records_v1 and choose(" 2 ") is records_v2
    for bad in ("3", "", "hai", "12"):
        raises(ValueError, "Giải pháp phải là 1 hoặc 2", lambda: choose(bad))
    e = make_energy()
    assert add_day(e, " 700 ") == 11 and e[-1] == 700 and add_day(e, "0") == 12 and add_day(e, "100000") == 13
    for bad in ("-5", "12.5", "abc", "100001", ""):
        raises(ValueError, "Lượng sạc phải là số nguyên từ 0 đến 100000", lambda: add_day(e, bad))
    assert len(e) == 13, "dữ liệu sai thì không thêm"


def check_compare():
    rng = random.Random(7)
    assert [random_case(rng, 8, 5) for _ in range(3)] == [[1, 3, 5, 0, 0], [0, 2, 4, 0, 4, 1, 0, 0], [3, 0, 1, 0, 4, 3]], "số ngày trước, rồi từng lượng sạc; chỉ dùng rng được truyền vào"
    state = random.getstate()
    assert compare(records_v1, records_v2, 7, 300) == (0, None)
    assert random.getstate() == state, "không dùng bộ sinh chung của module random"

    def equal_counts(energy):
        days, best = [], -1
        for k, value in enumerate(energy):
            if value >= best:
                days.append(k + 1)
                best = value
        return days

    assert compare(equal_counts, records_v1, 7, 300) == (112, [0, 2, 4, 0, 4, 1, 0, 0]), "bản coi ngày BẰNG kỷ lục là kỷ lục phải bị bắt"
    assert compare(equal_counts, records_v1, 7, 300) == (112, [0, 2, 4, 0, 4, 1, 0, 0]), "cùng hạt giống cùng kết quả"

    def sorting(energy):
        energy.sort()
        return records_v2(energy)

    wrong, case = compare(sorting, records_v1, 3, 200)
    assert wrong > 0 and case != sorted(case), "bộ báo ra là bộ gốc: mỗi hàm nhận một bản sao"


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        'Có 10 ngày',
        'Có 4 ngày kỷ lục: ngày 1, ngày 3, ngày 6, ngày 9',
        'Đang dùng giải pháp 1',
        'Có 4 ngày kỷ lục: ngày 1, ngày 3, ngày 6, ngày 9',
        'Đã thêm ngày 11: 655 kWh',
        'Có 4 ngày kỷ lục: ngày 1, ngày 3, ngày 6, ngày 9',
        'Đã thêm ngày 12: 700 kWh',
        'Có 5 ngày kỷ lục: ngày 1, ngày 3, ngày 6, ngày 9, ngày 12',
        'Hạt giống 7: hai giải pháp khớp cả 300 bộ',
        'n | giải pháp 1 (ms) | giải pháp 2 (ms)',
        'Lỗi: Giải pháp phải là 1 hoặc 2',
        'Lỗi: Lượng sạc phải là số nguyên từ 0 đến 100000',
        'Lỗi: Hạt giống phải là số nguyên từ 0 đến 9999',
        'Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 7.',
        'Tạm biệt!',
    ])


CHECKS = [
    ("Hai giải pháp cùng kết quả: ngày bằng kỷ lục, ngày đầu, rỗng, 600.000 ngày", check_records),
    ("Chọn giải pháp, thêm ngày mới", check_choose_add),
    ("Đối chiếu theo hạt giống: tái lập, bắt bản sai, truyền bản sao", check_compare),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '3',
    '2',
    '1',
    '3',
    '4',
    '655',
    '3',
    '4',
    '700',
    '3',
    '5',
    '7',
    '300',
    '6',
    '2',
    '5',
    '4',
    '-20',
    '5',
    'abc',
    '9',
    '7',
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
