import random
from ghep_phong import find_rooms, report

PRICES = [450, 520, 610, 700, 780, 890, 950]


def test_kich_ban_cua_de():
    assert report(PRICES, 1310) == "Ngân sách 1310: phòng 2 và 3 (610 + 700), 6 bước"
    assert report(PRICES, 1400) == "Ngân sách 1400: phòng 0 và 6 (450 + 950), 1 bước"
    assert report(PRICES, 1040) == "Ngân sách 1040: không có hai phòng nào, 6 bước"
    assert report(PRICES, 2000) == "Ngân sách 2000: không có hai phòng nào, 6 bước"


def test_rong_va_mot_phong():
    assert find_rooms([], 1400) == (None, 0)
    assert find_rooms([700], 1400) == (None, 0)
    assert find_rooms([700, 700], 1400) == ((0, 1), 1)


def test_khong_ghep_mot_phong_voi_chinh_no():
    for price in PRICES:
        rooms, steps = find_rooms(PRICES, 2 * price)
        assert rooms is None or rooms[0] < rooms[1]
        assert steps <= len(PRICES) - 1


def test_so_buoc_dem_ca_lan_tim_thay():
    assert find_rooms(PRICES, 1400)[1] == 1
    assert find_rooms(PRICES, 1340) == ((0, 5), 2)


def test_2000_phong_doi_chieu_vet_can():
    rng = random.Random(21)
    prices = sorted(rng.sample(range(300, 9000), 2000))
    co = set(prices)
    for budget in [rng.randint(700, 17000) for _ in range(300)]:
        rooms, steps = find_rooms(prices, budget)
        ton_tai = any(budget - p in co and budget - p != p for p in prices)
        assert steps <= 1999
        if rooms is None:
            assert not ton_tai
        else:
            assert rooms[0] < rooms[1] and prices[rooms[0]] + prices[rooms[1]] == budget
