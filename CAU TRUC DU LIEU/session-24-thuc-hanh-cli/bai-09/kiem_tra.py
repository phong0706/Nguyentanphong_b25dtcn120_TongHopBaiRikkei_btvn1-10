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
from xep_hang_tai_xe import make_drivers, slow_ranks, fast_ranks, ranking, add_driver, random_case, compare


def check_fast():
    counts = [count for code, count in make_drivers()]
    copy = list(counts)
    assert fast_ranks(counts) == [5, 2, 5, 1, 7, 2, 2, 8] == slow_ranks(counts), "ba tài xế 73 chuyến cùng hạng 2, hạng kế tiếp là 5"
    assert counts == copy, "không sửa counts"
    assert fast_ranks([]) == [] and fast_ranks([9]) == [1] and fast_ranks([4, 4, 4]) == [1, 1, 1] and fast_ranks([0, 5]) == [2, 1]
    rng = random.Random(24)
    for _ in range(400):
        case = [rng.randint(0, 5) for _ in range(rng.randint(0, 10))]
        assert fast_ranks(list(case)) == slow_ranks(case), case
    src = body_of(fast_ranks)
    assert ".count(" not in src and ".index(" not in src and "slow_ranks" not in src, "không gọi count, index, slow_ranks"
    big = [(k * 7919) % 2001 for k in range(200000)]
    got = run_limited(lambda: fast_ranks(big), 2, "200.000 tài xế phải xong trong 2 giây")
    assert len(got) == 200000 and got[big.index(2000)] == 1 and max(got) <= 200000


def check_ranking_add():
    d = make_drivers()
    copy = list(d)
    assert ranking(d) == [(1, 'LA102', 91), (2, 'LA101', 73), (2, 'LA103', 73), (2, 'LA106', 73), (5, 'LA104', 58), (5, 'LA107', 58), (7, 'LA108', 12), (8, 'LA105', 0)], "xếp theo hạng, cùng hạng theo mã"
    assert d == copy and ranking([]) == []
    codes = {code for code, count in d}
    assert add_driver(d, codes, " la109 ", " 91 ") == ("LA109", 91) and d[-1] == ("LA109", 91) and "LA109" in codes
    assert ranking(d)[:2] == [(1, "LA102", 91), (1, "LA109", 91)] and ranking(d)[2][0] == 3
    raises(ValueError, "Mã tài xế đã có: LA101", lambda: add_driver(d, codes, "la101", "5"))
    raises(ValueError, "Mã tài xế phải có dạng LA và 3 chữ số", lambda: add_driver(d, codes, "LA10", "5"))
    raises(ValueError, "Mã tài xế phải có dạng LA và 3 chữ số", lambda: add_driver(d, codes, "LB110", "5"))
    raises(ValueError, "Số chuyến phải là số nguyên từ 0 đến 2000", lambda: add_driver(d, codes, "LA110", "2001"))
    raises(ValueError, "Số chuyến phải là số nguyên từ 0 đến 2000", lambda: add_driver(d, codes, "LA110", "-3"))
    assert len(d) == 9 and "LA110" not in codes, "dữ liệu sai thì không thêm"


def check_compare():
    rng = random.Random(7)
    assert [random_case(rng, 8, 4) for _ in range(3)] == [[1, 3, 0, 0, 4], [2], []], "số tài xế trước, rồi từng số chuyến; chỉ dùng rng được truyền vào"
    state = random.getstate()
    assert compare(slow_ranks, fast_ranks, 7, 300) == (0, None)
    assert random.getstate() == state, "không dùng bộ sinh chung của module random"

    def dense(counts):
        order = sorted(set(counts), reverse=True)
        return [order.index(c) + 1 for c in counts]

    assert compare(slow_ranks, dense, 7, 300) == (133, [1, 0, 0, 3, 3, 0, 1, 0]), "bản xếp hạng liền nhau 1, 2, 2, 3 phải bị bắt"
    assert compare(slow_ranks, dense, 7, 300) == (133, [1, 0, 0, 3, 3, 0, 1, 0]), "cùng hạt giống cùng kết quả"

    def sorting(counts):
        counts.sort()
        return slow_ranks(counts)

    cases_rng = random.Random(5)
    cases = [random_case(cases_rng, 8, 4) for _ in range(200)]
    want = [c for c in cases if slow_ranks(sorted(c)) != slow_ranks(c)]
    assert compare(slow_ranks, sorting, 5, 200) == (len(want), want[0]), "mỗi hàm nhận một bản sao; bộ báo ra là bộ gốc"


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        'Hạng 1 | LA102 | 91 chuyến',
        'Hạng 2 | LA101 | 73 chuyến',
        'Hạng 2 | LA103 | 73 chuyến',
        'Hạng 2 | LA106 | 73 chuyến',
        'Hạng 5 | LA104 | 58 chuyến',
        'Hạng 5 | LA107 | 58 chuyến',
        'Hạng 7 | LA108 | 12 chuyến',
        'Hạng 8 | LA105 | 0 chuyến',
        'Có 8 tài xế',
        'Hạt giống 7: bản mới khớp bản cũ ở cả 300 bộ',
        'Đã thêm LA109: 91 chuyến',
        'Hạng 1 | LA102 | 91 chuyến',
        'Hạng 1 | LA109 | 91 chuyến',
        'Hạng 3 | LA101 | 73 chuyến',
        'Hạng 3 | LA103 | 73 chuyến',
        'Hạng 3 | LA106 | 73 chuyến',
        'Hạng 6 | LA104 | 58 chuyến',
        'Hạng 6 | LA107 | 58 chuyến',
        'Hạng 8 | LA108 | 12 chuyến',
        'Hạng 9 | LA105 | 0 chuyến',
        'Có 9 tài xế',
        'n | bản cũ (ms) | bản mới (ms)',
        'Lỗi: Mã tài xế đã có: LA101',
        'Lỗi: Mã tài xế phải có dạng LA và 3 chữ số',
        'Lỗi: Số chuyến phải là số nguyên từ 0 đến 2000',
        'Lỗi: Hạt giống phải là số nguyên từ 0 đến 9999',
        'Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.',
        'Tạm biệt!',
    ])


CHECKS = [
    ("Bản mới cùng kết quả bản cũ: đồng hạng, rỗng, 200.000 tài xế", check_fast),
    ("Bảng xếp hạng, thêm tài xế", check_ranking_add),
    ("Đối chiếu theo hạt giống: tái lập, bắt bản sai, truyền bản sao", check_compare),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '3',
    '7',
    '300',
    '2',
    'la109',
    '91',
    '1',
    '4',
    '2',
    'LA101',
    '5',
    '2',
    'LA10',
    '5',
    '2',
    'LA110',
    '5000',
    '3',
    'x',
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
