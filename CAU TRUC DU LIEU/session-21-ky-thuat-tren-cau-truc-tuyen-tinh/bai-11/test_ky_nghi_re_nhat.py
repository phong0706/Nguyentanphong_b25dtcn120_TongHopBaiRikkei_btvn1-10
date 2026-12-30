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
from ky_nghi_re_nhat import window_totals, cheapest_stay, stays_within, stay_report

NIGHTLY = [800, 800, 950, 1200, 1200, 800, 750, 750, 800, 950, 1300, 1300, 850, 700]


def test_kich_ban_cua_de():
    assert stay_report(NIGHTLY, 3, 2500) == ["3 đêm rẻ nhất: nhận ngày 5, tổng 2300", "Vừa ngân sách 2500: nhận ngày 5, 6, 7"]
    assert stay_report(NIGHTLY, 3, 2000) == ["3 đêm rẻ nhất: nhận ngày 5, tổng 2300", "Vừa ngân sách 2000: nhận ngày không có ngày nào"]
    assert stay_report(NIGHTLY, 14, 14000) == ["14 đêm rẻ nhất: nhận ngày 0, tổng 13150", "Vừa ngân sách 14000: nhận ngày 0"]
    assert stay_report(NIGHTLY, 15, 9999) == ["15 đêm: bảng giá chỉ có 14 đêm"]


def test_tong_cac_ky_nghi():
    assert window_totals(NIGHTLY, 3) == [2550, 2950, 3350, 3200, 2750, 2300, 2300, 2500, 3050, 3550, 3450, 2850]
    assert window_totals(NIGHTLY, 1) == NIGHTLY
    assert window_totals([], 2) == []


def test_bang_gia_thi_lay_ngay_som_nhat():
    assert cheapest_stay([500, 300, 300, 500, 300, 300], 2) == (1, 600)
    assert cheapest_stay([700, 700, 700], 1) == (0, 700)
    assert cheapest_stay([700], 2) is None


def test_so_dem_khong_hop_le():
    for k in (0, -1):
        for func in (window_totals, cheapest_stay):
            try:
                func(NIGHTLY, k)
            except ValueError as error:
                assert str(error) == "số đêm phải lớn hơn 0"
            else:
                assert False, "số đêm <= 0 phải báo ValueError"


def test_doi_chieu_cach_tinh_lai():
    rng = random.Random(21)
    for _ in range(300):
        a = [rng.choice([600, 750, 800, 950, 1200]) for _ in range(rng.randint(0, 20))]
        k = rng.randint(1, 22)
        budget = rng.randint(1, 20) * 500
        brute = [sum(a[i:i + k]) for i in range(len(a) - k + 1)]
        assert window_totals(a, k) == brute
        assert stays_within(a, k, budget) == [i for i in range(len(brute)) if brute[i] <= budget]
        assert cheapest_stay(a, k) == ((brute.index(min(brute)), min(brute)) if brute else None)


def test_365000_dem_trong_2_giay():
    a = [600 + (k * 37) % 900 for k in range(365000)]
    result = run_limited(lambda: cheapest_stay(a, 90000), 2, "quá 2 giây: không tính lại tổng của cả kỳ nghỉ ở mỗi bước")
    totals_dau = sum(a[:90000])
    assert result is not None and result[1] <= totals_dau
