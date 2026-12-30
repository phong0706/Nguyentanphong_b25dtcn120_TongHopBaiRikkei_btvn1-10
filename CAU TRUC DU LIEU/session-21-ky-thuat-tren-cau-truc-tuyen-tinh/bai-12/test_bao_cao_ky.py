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
from bao_cao_ky import build_prefix, period_total, week_totals, growth, period_line, report

REVENUE = [42, 38, 51, 60, 75, 80, 47, 39, 55, 63, 70, 88, 91, 52, 44, 58]


def test_kich_ban_cua_de():
    assert report(REVENUE, [(8, 14), (4, 6), (15, 16), (3, 5), (1, 16), (5, 3)]) == [
        "Tuần 1: 393 | Tuần 2: 458 | Tuần 3: 102",
        "Ngày 8 đến 14: 458 triệu, kỳ trước 393, chênh +65", "Ngày 4 đến 6: 215 triệu, kỳ trước 131, chênh +84",
        "Ngày 15 đến 16: 102 triệu, kỳ trước 143, chênh -41", "Ngày 3 đến 5: 186 triệu, chưa đủ dữ liệu kỳ trước",
        "Ngày 1 đến 16: 953 triệu, chưa đủ dữ liệu kỳ trước", "Ngày 5 đến 3: khoảng ngày không hợp lệ"]


def test_khoang_ngay_khong_hop_le():
    prefix = build_prefix(REVENUE)
    for first, last in [(5, 3), (0, 4), (10, 17), (17, 17), (-1, 2)]:
        try:
            period_total(prefix, first, last)
        except ValueError as error:
            assert str(error) == "khoảng ngày không hợp lệ"
        else:
            assert False, f"ngày {first} đến {last} phải báo ValueError"
        assert period_line(prefix, first, last) == f"Ngày {first} đến {last}: khoảng ngày không hợp lệ"


def test_tuan_cuoi_thieu_ngay_va_so_rong():
    assert week_totals(build_prefix(REVENUE)) == [393, 458, 102]
    assert week_totals(build_prefix(REVENUE[:14])) == [393, 458]
    assert week_totals(build_prefix(REVENUE[:3])) == [131]
    assert week_totals(build_prefix([])) == []
    assert report([], [(1, 1)]) == ["Chưa có doanh thu", "Ngày 1 đến 1: khoảng ngày không hợp lệ"]


def test_ky_truoc_vua_khit_dau_so():
    prefix = build_prefix(REVENUE)
    assert growth(prefix, 2, 2) == (38, 42, -4)
    assert growth(prefix, 1, 1) == (42, None, None)
    assert growth(prefix, 9, 16) == (521, 432, 89)
    assert growth(prefix, 8, 16) == (560, None, None)
    assert period_line(prefix, 2, 2) == "Ngày 2 đến 2: 38 triệu, kỳ trước 42, chênh -4"
    assert "chênh +0" in period_line(build_prefix([5, 5]), 2, 2)


def test_doi_chieu_cong_truc_tiep():
    rng = random.Random(21)
    for _ in range(200):
        revenue = [rng.randint(0, 99) for _ in range(rng.randint(1, 40))]
        prefix = build_prefix(revenue)
        first = rng.randint(1, len(revenue))
        last = rng.randint(first, len(revenue))
        assert period_total(prefix, first, last) == sum(revenue[first - 1:last])
        assert week_totals(prefix) == [sum(revenue[k:k + 7]) for k in range(0, len(revenue), 7)]


def test_100000_ngay_100000_ky_trong_2_giay():
    rng = random.Random(21)
    revenue = [rng.randint(10, 99) for _ in range(100000)]
    periods = []
    for _ in range(100000):
        first = rng.randint(1, 100000)
        periods.append((first, rng.randint(first, 100000)))
    lines = run_limited(lambda: report(revenue, periods), 2, "quá 2 giây: mỗi kỳ chỉ được dùng vài phép trừ trên mảng cộng dồn")
    assert len(lines) == 100001
