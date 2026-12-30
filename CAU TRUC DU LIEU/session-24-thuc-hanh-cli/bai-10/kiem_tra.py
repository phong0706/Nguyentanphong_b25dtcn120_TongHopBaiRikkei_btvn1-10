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
from chia_nhom import make_students, ai_groups, groups_brute, groups, check_case, random_case, compare, shrink


def fails(students, size):
    return any(check_case(ai_groups, groups_brute, students, size))


def check_groups():
    s = make_students()
    copy = list(s)
    assert groups(s, 3) == [["An", "Bình", "Chi"], ["Dũng", "Giang", "Hà"], ["Khoa", "Linh"]], "nhóm cuối giữ số học sinh còn dư"
    assert groups(s, 4) == [s[:4], s[4:]] and groups(s, 8) == [s] and groups(s, 20) == [s] and len(groups(s, 1)) == 8
    assert s == copy, "không sửa students"
    assert groups([], 3) == [] and groups(["An"], 1) == [["An"]] and groups(["An"], 2) == [["An"]]
    raises(ValueError, "Số người mỗi nhóm phải lớn hơn 0", lambda: groups(s, 0))
    raises(ValueError, "Số người mỗi nhóm phải lớn hơn 0", lambda: groups([], -2))
    rng = random.Random(24)
    for _ in range(400):
        case = [rng.randint(1, 9) for _ in range(rng.randint(0, 9))]
        size = rng.randint(1, 10)
        assert groups(list(case), size) == groups_brute(case, size), (case, size)
    src = body_of(groups)
    assert "pop(" not in src and "groups_brute" not in src and "remove(" not in src, "không dùng pop, remove; không gọi bản đối chứng"
    big = list(range(400000))
    got = run_limited(lambda: groups(big, 3), 2, "400.000 học sinh phải xong trong 2 giây")
    assert len(got) == 133334 and got[-1] == [399999] and got[0] == [0, 1, 2]


def check_case_compare():
    s = make_students()
    assert check_case(ai_groups, groups_brute, s, 3) == (True, True) and s == make_students(), "func chạy trên bản sao"
    assert check_case(ai_groups, groups_brute, [1, 2, 3, 4], 2) == (False, True), "chia hết: kết quả đúng nhưng dữ liệu bị lấy ra hết"
    assert check_case(ai_groups, groups_brute, [1], 2) == (True, False), "ít hơn một nhóm: bản AI bỏ mất học sinh, không sửa dữ liệu"
    assert check_case(ai_groups, groups_brute, [], 3) == (False, False) and check_case(groups_brute, groups_brute, s, 3) == (False, False)
    rng = random.Random(7)
    assert [random_case(rng, 6) for _ in range(3)] == [([1, 2], 2), ([1, 2, 3], 6), ([], 1)], "số học sinh trước, rồi số người mỗi nhóm; chỉ dùng rng được truyền vào"
    state = random.getstate()
    assert compare(ai_groups, groups_brute, 7, 300) == (150, 138, ([1, 2], 2))
    assert compare(ai_groups, groups_brute, 8, 300) == (174, 142, ([1], 3)) and compare(ai_groups, groups_brute, 7, 300) == (150, 138, ([1, 2], 2))
    assert random.getstate() == state, "không dùng bộ sinh chung của module random"
    assert compare(groups_brute, groups_brute, 7, 300) == (0, 0, None) and compare(groups, groups_brute, 9, 300) == (0, 0, None)


def check_shrink():
    first = (150, 138, ([1, 2], 2))[2]
    keep = list(first[0])
    assert shrink(first[0], first[1], fails) == ([2], 1, 4), "thứ tự thử và số lần thử phải đúng như đề"
    assert first[0] == keep, "không sửa bộ gốc"
    first = (174, 142, ([1], 3))[2]
    assert shrink(first[0], first[1], fails) == ([1], 1, 5)
    only_wrong = lambda students, size: check_case(ai_groups, groups_brute, students, size)[0]
    assert shrink([1, 2, 3, 4, 5, 6, 7], 3, only_wrong) == ([1, 2, 3, 4, 5, 6, 7], 2, 16), "chỉ xét lỗi sai kết quả"
    assert shrink([5, 9, 5, 7, 9, 1], 4, lambda students, size: students.count(9) >= 2 and size >= 2) == ([9, 9], 2, 17), "bỏ hết phần thừa rồi mới giảm size; giảm xong phải thử bỏ lại"
    raises(ValueError, "Bộ dữ liệu không làm hàm lỗi", lambda: shrink([], 2, fails))
    rng = random.Random(24)
    for _ in range(200):
        students, size = random_case(rng, 7)
        if not fails(students, size):
            continue
        small, small_size, tries = shrink(students, size, fails)
        assert fails(small, small_size) and 1 <= small_size <= size and len(small) <= len(students), (students, size)
        assert all(not fails(small[:j] + small[j + 1:], small_size) for j in range(len(small))), "bỏ thêm một học sinh thì hết lỗi"
        assert small_size == 1 or not fails(small, small_size - 1), "giảm size thêm 1 thì hết lỗi"


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        'Có 8 học sinh',
        "Bản AI: 2 nhóm, nhóm cuối ['Dũng', 'Giang', 'Hà']",
        "Bản của bạn: 3 nhóm, nhóm cuối ['Khoa', 'Linh']",
        'Hạt giống 7: bản AI sai kết quả 150/300 bộ, sửa dữ liệu 138/300 bộ',
        'Bộ lỗi đầu tiên: học sinh [1, 2], nhóm 2 người',
        'Bộ lỗi đầu tiên: học sinh [1, 2], nhóm 2 người',
        'Thu nhỏ còn: học sinh [2], nhóm 1 người sau 4 lần thử',
        'Hạt giống 7: bản của bạn khớp cả 300 bộ, không sửa dữ liệu',
        "Bản AI: 2 nhóm, nhóm cuối ['Giang', 'Hà', 'Khoa', 'Linh']",
        "Bản của bạn: 2 nhóm, nhóm cuối ['Giang', 'Hà', 'Khoa', 'Linh']",
        'n | bản AI (ms) | bản của bạn (ms)',
        'Lỗi: Số người mỗi nhóm phải là số nguyên từ 1 đến 50',
        'Bộ lỗi đầu tiên: học sinh [1], nhóm 3 người',
        'Thu nhỏ còn: học sinh [1], nhóm 1 người sau 5 lần thử',
        'Lỗi: Hạt giống phải là số nguyên từ 0 đến 9999',
        'Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 7.',
        'Tạm biệt!',
    ])


CHECKS = [
    ("Bản của bạn: nhóm cuối còn dư, size sai, không sửa dữ liệu, 400.000 học sinh", check_groups),
    ("Xét một bộ và đối chiếu theo hạt giống: sai kết quả, sửa dữ liệu, tái lập", check_case_compare),
    ("Thu nhỏ hai chiều: bỏ học sinh rồi giảm số người mỗi nhóm", check_shrink),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    '3',
    '3',
    '7',
    '300',
    '5',
    '7',
    '300',
    '4',
    '7',
    '300',
    '2',
    '4',
    '6',
    '2',
    '0',
    '5',
    '8',
    '300',
    '3',
    '10000',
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
