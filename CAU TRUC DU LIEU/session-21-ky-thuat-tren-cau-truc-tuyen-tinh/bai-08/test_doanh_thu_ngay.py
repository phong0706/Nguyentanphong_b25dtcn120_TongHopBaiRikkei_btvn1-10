import threading as _threading

_threading.stack_size(64 * 1024 * 1024)


def run_limited(task, seconds, message):
    """Chạy task tối đa seconds giây; quá giờ thì test thất bại với lời nhắn message."""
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


import random
from doanh_thu_ngay import build_prefix, period_total, answer_all

REVENUE = [42, 38, 51, 60, 75, 80, 47, 39, 55, 63]


def test_kich_ban_cua_de():
    assert answer_all(REVENUE, [(1, 10), (3, 5), (7, 7), (1, 1), (10, 10)]) == [
        "Ngày 1 đến 10: 550 triệu đồng", "Ngày 3 đến 5: 186 triệu đồng", "Ngày 7 đến 7: 47 triệu đồng",
        "Ngày 1 đến 1: 42 triệu đồng", "Ngày 10 đến 10: 63 triệu đồng"]


def test_mot_ngay_bang_chinh_doanh_thu_ngay_do():
    prefix = build_prefix(REVENUE)
    for day in range(1, 11):
        assert period_total(prefix, day, day) == REVENUE[day - 1]


def test_moi_khoang_ngay():
    prefix = build_prefix(REVENUE)
    for first in range(1, 11):
        for last in range(first, 11):
            assert period_total(prefix, first, last) == sum(REVENUE[first - 1:last])


def test_khong_co_cau_hoi():
    assert answer_all(REVENUE, []) == []
    assert build_prefix([]) == [0]


def test_20000_ngay_20000_cau_hoi_trong_2_giay():
    rng = random.Random(21)
    revenue = [rng.randint(10, 99) for _ in range(20000)]
    queries = []
    for _ in range(20000):
        first = rng.randint(1, 20000)
        queries.append((first, rng.randint(first, 20000)))
    lines = run_limited(lambda: answer_all(revenue, queries), 2, "quá 2 giây: mảng cộng dồn chỉ được dựng một lần cho mọi câu hỏi")
    assert len(lines) == 20000
    first, last = queries[0]
    assert lines[0] == f"Ngày {first} đến {last}: {sum(revenue[first - 1:last])} triệu đồng"
