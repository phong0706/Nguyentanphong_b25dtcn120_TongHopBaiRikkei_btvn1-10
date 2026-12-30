import random
from ghep_dich_vu import find_combo, report

PRICES = [150, 320, 480, 250, 600, 410]


def test_kich_ban_cua_de():
    assert report(PRICES, 730) == "Voucher 730: dịch vụ 1 và 5 (320 + 410), xét 9 cặp"
    assert report(PRICES, 1080) == "Voucher 1080: dịch vụ 2 và 4 (480 + 600), xét 11 cặp"
    assert report(PRICES, 960) == "Voucher 960: không có cặp nào, xét 15 cặp"
    assert report(PRICES, 300) == "Voucher 300: không có cặp nào, xét 15 cặp"


def test_rong_va_mot_dich_vu():
    assert find_combo([], 500) == (None, 0)
    assert find_combo([480], 960) == (None, 0)
    assert find_combo([480, 480], 960) == ((0, 1), 1)


def test_cap_dau_va_cap_cuoi():
    assert find_combo(PRICES, 470) == ((0, 1), 1)
    assert find_combo(PRICES, 1010) == ((4, 5), 15)


def test_khong_ghep_mot_dich_vu_voi_chinh_no():
    for k, price in enumerate(PRICES):
        combo, pairs = find_combo(PRICES, 2 * price)
        assert combo is None or combo[0] < combo[1], f"dịch vụ {k} bị ghép với chính nó"


def test_300_dich_vu_ngau_nhien():
    rng = random.Random(21)
    prices = [rng.randint(50, 900) for _ in range(300)]
    for voucher in [rng.randint(100, 1800) for _ in range(20)] + [5000]:
        combo, pairs = find_combo(prices, voucher)
        co = any(prices[i] + prices[j] == voucher for i in range(300) for j in range(i + 1, 300))
        if combo is None:
            assert not co and pairs == 300 * 299 // 2
        else:
            i, j = combo
            assert i < j and prices[i] + prices[j] == voucher
