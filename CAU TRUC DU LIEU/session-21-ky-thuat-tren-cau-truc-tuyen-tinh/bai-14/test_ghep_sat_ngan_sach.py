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
from ghep_sat_ngan_sach import best_pair_brute, best_pair, best_line, answer_groups

PRICES = [450, 520, 610, 700, 780, 890, 950]


def test_kich_ban_cua_de():
    assert answer_groups([700, 450, 950, 610, 520, 890, 780], [1500, 1450, 1000, 900, 5000]) == [
        "Ngân sách 1500: phòng 2 và 5 (610 + 890 = 1500), dư 0", "Ngân sách 1450: phòng 1 và 5 (520 + 890 = 1410), dư 40",
        "Ngân sách 1000: phòng 0 và 1 (450 + 520 = 970), dư 30", "Ngân sách 900: không có hai phòng nào vừa",
        "Ngân sách 5000: phòng 5 và 6 (890 + 950 = 1840), dư 3160"]


def test_rong_mot_phong_va_khong_ghep_voi_chinh_no():
    assert best_pair([], 5000) is None and best_pair([700], 5000) is None
    assert best_pair([700, 800], 1400) is None, "không ghép phòng 700 với chính nó"
    assert best_pair([700, 700], 1400) == ((0, 1), 1400)


def test_bang_tong_lay_cap_co_lo_nho_nhat():
    assert best_pair([100, 200, 300, 400], 500) == ((0, 3), 500)
    assert best_pair([500, 500, 500], 1000) == ((0, 2), 1000)
    assert best_pair_brute([100, 200, 300, 400], 500) == ((0, 3), 500)


def test_vua_dung_ngan_sach_va_sat_ngan_sach():
    assert best_pair(PRICES, 1400) == ((0, 6), 1400)
    assert best_pair(PRICES, 1399)[1] == 1390
    assert best_pair(PRICES, 969) is None and best_pair(PRICES, 970) == ((0, 1), 970)


def test_khong_doi_list_goc():
    prices = [700, 450, 950]
    answer_groups(prices, [1200, 2000])
    assert prices == [700, 450, 950]


def test_doi_chieu_vet_can_tren_500_bo_nho():
    rng = random.Random(21)
    for _ in range(500):
        a = sorted(rng.randint(3, 20) * 50 for _ in range(rng.randint(0, 9)))
        budget = rng.randint(4, 45) * 50
        x, y = best_pair_brute(a, budget), best_pair(a, budget)
        assert (x is None) == (y is None), (a, budget)
        if y is not None:
            (lo, hi), total = y
            assert 0 <= lo < hi < len(a) and a[lo] + a[hi] == total <= budget and total == x[1], (a, budget, x, y)


def test_100000_phong_20_ngan_sach_trong_2_giay():
    prices = list(range(300, 100300))
    lines = run_limited(lambda: answer_groups(prices, [150000 + k for k in range(20)]), 2, "quá 2 giây: mỗi ngân sách chỉ được duyệt list một lượt bằng hai con trỏ")
    assert lines[0].endswith("dư 0") and len(lines) == 20
