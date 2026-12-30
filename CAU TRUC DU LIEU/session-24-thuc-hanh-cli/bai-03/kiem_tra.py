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
from doi_chieu_lo import second_brute, second_fast, second_new, parse_weights, random_case, compare


class CountingRng:
    """Bộ sinh ghi lại mọi lời gọi randint."""
    def __init__(self, seed):
        self.rng, self.calls = random.Random(seed), []

    def randint(self, low, high):
        self.calls.append((low, high))
        return self.rng.randint(low, high)


def check_second_new():
    assert second_new([5, 5, 3]) == 5, "hai kiện cùng nặng nhất: khối lượng lớn thứ hai vẫn là 5"
    assert second_new([4, 9]) == 4 and second_new([9, 4]) == 4 and second_new([7, 7]) == 7 and second_new([3, 8, 8, 8]) == 8
    assert second_new([]) is None and second_new([6]) is None
    weights = [2, 9, 4, 9, 1]
    assert second_new(weights) == 9 and weights == [2, 9, 4, 9, 1], "không sửa lô truyền vào"
    src = body_of(second_new)
    assert "sort" not in src and "max(weights)" not in src and "set(" not in src, "duyệt một lượt, không xếp"
    rng = random.Random(24)
    for _ in range(500):
        case = [rng.randint(1, 4) for _ in range(rng.randint(0, 7))]
        assert second_new(list(case)) == second_brute(case), case
    big = list(range(1, 400001))
    assert run_limited(lambda: second_new(big), 2, "400.000 kiện phải xong trong 2 giây") == 399999


def check_random_case():
    rng = random.Random(7)
    assert [random_case(rng, 6, 3) for _ in range(4)] == [[1, 2], [1, 1, 3, 1, 2], [1, 3, 1, 1], []], "số kiện trước, rồi từng khối lượng; chỉ dùng rng được truyền vào"
    counter = CountingRng(1)
    case = random_case(counter, 6, 3)
    assert counter.calls == [(0, 6)] + [(1, 3)] * len(case)
    state = random.getstate()
    random_case(random.Random(3), 6, 3)
    assert random.getstate() == state, "không dùng bộ sinh chung của module random"
    assert parse_weights("5 3 5") == [5, 3, 5] and parse_weights("  ") == [] and parse_weights("1000") == [1000]
    raises(ValueError, "Khối lượng phải là số nguyên từ 1 đến 1000: 0", lambda: parse_weights("5 0"))
    raises(ValueError, "Khối lượng phải là số nguyên từ 1 đến 1000: 2.5", lambda: parse_weights("2.5"))
    raises(ValueError, "Một lô có tối đa 30 kiện", lambda: parse_weights("4 " * 31))


def check_compare():
    assert compare(second_fast, second_brute, 7, 200, 6, 3) == (63, 9, [3, 1, 3, 3, 2])
    assert compare(second_fast, second_brute, 8, 200, 6, 3) == (71, 6, [3, 1, 2, 3, 1, 2])
    assert compare(second_fast, second_brute, 7, 200, 6, 3) == (63, 9, [3, 1, 3, 3, 2]), "cùng hạt giống phải cho cùng kết quả"
    assert compare(second_fast, second_brute, 7, 200, 6, 1000) == (0, None, None), "khối lượng 1 đến 1000 hiếm khi trùng: không lô nào sai"
    assert compare(second_brute, second_brute, 5, 50, 6, 3) == (0, None, None)

    def sorting_fast(weights):
        weights.sort()
        return None if len(weights) < 2 else weights[-2] + (1 if len(weights) == 3 else 0)

    wrong, index, case = compare(sorting_fast, second_brute, 7, 200, 6, 3)
    rng = random.Random(7)
    cases = [random_case(rng, 6, 3) for _ in range(200)]
    assert wrong == sum(1 for c in cases if len(c) == 3) and case == cases[index - 1], "lô báo ra là lô gốc, không phải bản đã bị hàm xếp lại"


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        'Lô [5, 5, 3]: vét cạn 5 | bản nhanh 3 | bản viết lại 5',
        'Hạt giống 7, 200 lô, khối lượng 1 đến 3: bản nhanh sai 63 lô, lô sai đầu tiên là lô 9: [3, 1, 3, 3, 2]',
        'Hạt giống 7, 200 lô, khối lượng 1 đến 3: bản viết lại khớp cả 200 lô',
        'Các lô sinh ra có khối lượng từ 1 đến 1000',
        'Hạt giống 7, 200 lô, khối lượng 1 đến 1000: bản nhanh khớp cả 200 lô',
        'Lô [4, 9]: vét cạn 4 | bản nhanh 4 | bản viết lại 4',
        'Lô []: vét cạn None | bản nhanh None | bản viết lại None',
        'Lỗi: Khối lượng phải là số nguyên từ 1 đến 1000: 0',
        'Lỗi: Hạt giống phải là số nguyên từ 0 đến 9999',
        'Lỗi: Khối lượng lớn nhất phải là số nguyên từ 1 đến 1000',
        'Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.',
        'Tạm biệt!',
    ])


CHECKS = [
    ("Bản viết lại second_new: kiện cùng nặng nhất, một lượt, 400.000 kiện", check_second_new),
    ("Sinh lô theo hạt giống, đọc khối lượng", check_random_case),
    ("Đối chiếu: số lô sai, lô sai đầu tiên, tái lập, truyền bản sao", check_compare),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '5 5 3',
    '2',
    '7',
    '200',
    '3',
    '7',
    '200',
    '4',
    '1000',
    '2',
    '7',
    '200',
    '1',
    '4 9',
    '1',
    '',
    '1',
    '5 0',
    '2',
    'abc',
    '4',
    '0',
    '6',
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
