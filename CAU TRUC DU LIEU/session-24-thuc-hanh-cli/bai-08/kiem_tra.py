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
from muc_pho_bien import make_minutes, mode_draft, mode_v1, mode_v2, choose, violations, random_case, property_check


def reference(minutes):
    if not minutes:
        return None
    top = max(minutes.count(v) for v in minutes)
    return min(v for v in minutes if minutes.count(v) == top)


def check_mode():
    m = make_minutes()
    copy = list(m)
    for func in (mode_v1, mode_v2):
        assert func(m) == 12, "12 phút và 45 phút cùng có 3 lượt: lấy mức nhỏ hơn"
        assert func([]) is None and func([30]) == 30 and func([9, 9, 4, 4, 4, 9]) == 4 and func([7, 5, 6]) == 5
        assert func([45, 45, 3]) == 45, "mức nhiều lượt hơn thắng mức nhỏ hơn"
    assert m == copy
    rng = random.Random(24)
    for _ in range(400):
        case = [rng.randint(1, 5) for _ in range(rng.randint(0, 10))]
        want = reference(case)
        assert mode_v1(list(case)) == want and mode_v2(list(case)) == want, case
    src = body_of(mode_v2)
    assert ".count(" not in src and "sorted(" not in src and ".sort(" not in src, "giải pháp 2 không gọi count, không xếp"
    big = [k % 5000 for k in range(400000)] + [77]
    assert run_limited(lambda: mode_v2(big), 2, "400.000 lượt xem phải xong trong 2 giây") == 77
    assert choose("1") is mode_v1 and choose(" 2") is mode_v2 and choose("3") is mode_draft
    for bad in ("0", "4", "", "hai"):
        raises(ValueError, "Giải pháp phải là 1, 2 hoặc 3", lambda: choose(bad))


def check_violations():
    m = make_minutes()
    copy = list(m)
    assert violations(m, 12) == [] and violations([], None) == [] and violations([30], 30) == []
    assert violations(m, 45) == ["chưa phải nhỏ nhất trong các mức hòa"]
    assert violations(m, 3) == ["chưa phải nhiều nhất"] and violations(m, 44) == ["chưa phải nhiều nhất"]
    assert violations(m, 20) == ["không có trong dữ liệu"] and violations(m, None) == ["không có trong dữ liệu"]
    assert violations([], 0) == ["rỗng phải trả None"] and violations([], 12) == ["rỗng phải trả None"]
    assert violations([5, 5, 9], 9) == ["chưa phải nhiều nhất"] and violations([9, 5], 9) == ["chưa phải nhỏ nhất trong các mức hòa"]
    assert m == copy
    rng = random.Random(25)
    for _ in range(300):
        case = [rng.randint(1, 4) for _ in range(rng.randint(0, 8))]
        assert violations(case, reference(case)) == [], case
        for wrong in set(case) - {reference(case)}:
            assert len(violations(case, wrong)) == 1, (case, wrong)


def check_property():
    rng = random.Random(7)
    assert [random_case(rng, 8, 4) for _ in range(3)] == [[2, 4, 1, 1, 1], [1, 2, 1, 1, 4], [1, 2, 1, 4, 1, 1]], "số lượt xem trước, rồi từng số phút; chỉ dùng rng được truyền vào"
    state = random.getstate()
    assert property_check(mode_v1, 7, 300) == (0, None, []) and property_check(mode_v2, 8, 300) == (0, None, [])
    assert random.getstate() == state, "không dùng bộ sinh chung của module random"
    assert property_check(mode_draft, 7, 300) == (46, [1, 2, 3], ['chưa phải nhỏ nhất trong các mức hòa']), "bản nháp phải bị bắt"
    assert property_check(mode_draft, 8, 300) == (43, [1, 1, 4, 4], ['chưa phải nhỏ nhất trong các mức hòa']) and property_check(mode_draft, 7, 300) == (46, [1, 2, 3], ['chưa phải nhỏ nhất trong các mức hòa'])
    assert property_check(lambda minutes: minutes[0] if minutes else None, 7, 300) == (112, [2, 4, 1, 1, 1], ['chưa phải nhiều nhất'])
    assert property_check(lambda minutes: 0, 7, 50) == (50, [2, 4, 1, 1, 1], ['không có trong dữ liệu'])

    def sorting(minutes):
        minutes.sort()
        return minutes[-1] if minutes else None

    assert property_check(sorting, 0, 200) == (109, [3, 2, 2, 3, 2, 1, 3], ['chưa phải nhỏ nhất trong các mức hòa']), "bộ báo ra là bộ gốc: func nhận một bản sao"


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        'Có 10 lượt xem',
        'Phổ biến nhất: 12 phút, 3 lượt (giải pháp 2)',
        'Đang dùng bản nháp',
        'Phổ biến nhất: 12 phút, 3 lượt (bản nháp)',
        'Hạt giống 7: bản nháp vi phạm ở 46/300 bộ, bộ đầu tiên [1, 2, 3]: chưa phải nhỏ nhất trong các mức hòa',
        'Đang dùng giải pháp 1',
        'Hạt giống 7: giải pháp 1 đạt mọi tính chất trên 300 bộ',
        'Đã thêm lượt xem thứ 11: 45 phút',
        'Phổ biến nhất: 45 phút, 4 lượt (giải pháp 1)',
        'n | giải pháp 1 (ms) | giải pháp 2 (ms)',
        'Lỗi: Số phút phải là số nguyên từ 1 đến 45',
        'Lỗi: Giải pháp phải là 1, 2 hoặc 3',
        'Lỗi: Hạt giống phải là số nguyên từ 0 đến 9999',
        'Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 7.',
        'Tạm biệt!',
    ])


CHECKS = [
    ("Hai giải pháp cùng kết quả: mức hòa, rỗng, 400.000 lượt xem; chọn giải pháp", check_mode),
    ("Bốn tính chất của kết quả đúng", check_violations),
    ("Kiểm chứng theo tính chất: tái lập, bắt bản nháp, truyền bản sao", check_property),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '3',
    '2',
    '3',
    '3',
    '5',
    '7',
    '300',
    '2',
    '1',
    '5',
    '7',
    '300',
    '4',
    '45',
    '3',
    '6',
    '4',
    '60',
    '2',
    '4',
    '5',
    'abc',
    '8',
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
