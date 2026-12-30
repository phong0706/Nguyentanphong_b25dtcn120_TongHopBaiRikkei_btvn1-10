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
from dem_cach_ghep import count_pairs_brute, count_pairs, distinct_combos, combo_report

PRICES = [300, 150, 450, 300, 200, 400, 300, 150]


def test_kich_ban_cua_de():
    assert combo_report(PRICES, 600) == "Voucher 600: 6 cách ghép, 3 tổ hợp giá: 150 + 450, 200 + 400, 300 + 300"
    assert combo_report(PRICES, 450) == "Voucher 450: 6 cách ghép, 1 tổ hợp giá: 150 + 300"
    assert combo_report(PRICES, 999) == "Voucher 999: không có cách ghép"
    assert combo_report(PRICES, 300) == "Voucher 300: 1 cách ghép, 1 tổ hợp giá: 150 + 150"


def test_nhieu_dich_vu_cung_gia():
    assert count_pairs([250, 250, 250, 250], 500) == 6
    assert distinct_combos([250, 250, 250, 250], 500) == [(250, 250)]
    assert count_pairs([100, 400, 100, 400, 100], 500) == 6
    assert distinct_combos([100, 400, 100, 400, 100], 500) == [(100, 400)]


def test_khong_ghep_mot_dich_vu_voi_chinh_no():
    assert count_pairs([300], 600) == 0 and distinct_combos([300], 600) == []
    assert count_pairs([300, 100, 200], 600) == 0 and distinct_combos([300, 100, 200], 600) == []
    assert count_pairs([300, 300], 600) == 1 and distinct_combos([300, 300], 600) == [(300, 300)]


def test_rong_va_khong_co_cap():
    assert count_pairs([], 600) == 0 and distinct_combos([], 600) == []
    assert combo_report([], 600) == "Voucher 600: không có cách ghép"
    assert combo_report([100, 200], 50) == "Voucher 50: không có cách ghép"


def test_to_hop_xep_tang_dan_va_khong_doi_list():
    prices = [900, 100, 500, 500, 300, 700]
    assert distinct_combos(prices, 1000) == [(100, 900), (300, 700), (500, 500)]
    assert prices == [900, 100, 500, 500, 300, 700]


def test_khop_vet_can_tren_500_bo_nho():
    rng = random.Random(21)
    for _ in range(500):
        prices = [rng.randint(1, 8) * 50 for _ in range(rng.randint(0, 10))]
        voucher = rng.randint(2, 16) * 50
        assert count_pairs(prices, voucher) == count_pairs_brute(prices, voucher), (prices, voucher)
        combos = distinct_combos(prices, voucher)
        want = sorted(set((min(prices[i], prices[j]), max(prices[i], prices[j])) for i in range(len(prices)) for j in range(i + 1, len(prices)) if prices[i] + prices[j] == voucher))
        assert combos == want, (prices, voucher)


def test_200000_gia_trong_2_giay():
    prices = [(k % 1000) * 10 + 10 for k in range(200000)]
    assert run_limited(lambda: count_pairs(prices, 10010), 2, "quá 2 giây: chỉ được duyệt một lượt") == 200 * 200 * 1000 // 2
    assert len(run_limited(lambda: distinct_combos(prices, 10010), 2, "quá 2 giây")) == 500
