import random
from gia_tot import cheapest_k


def test_ba_gia_thap_nhat():
    assert cheapest_k([259, 99, 149, 389, 129, 99, 459, 75, 199], 3) == [75, 99, 99]


def test_khong_sua_list_goc():
    prices = [30, 10, 20, 5]
    cheapest_k(prices, 2)
    assert prices == [30, 10, 20, 5]


def test_k_khong_duong():
    assert cheapest_k([3, 1, 2], 0) == []
    assert cheapest_k([3, 1, 2], -2) == []


def test_k_lon_hon_so_mon():
    assert cheapest_k([120, 80, 95, 60], 10) == [60, 80, 95, 120]
    assert cheapest_k([], 3) == []


def test_ngau_nhien():
    rng = random.Random(6)
    for _ in range(300):
        data = [rng.randint(10, 500) for _ in range(rng.randint(0, 15))]
        k = rng.randint(-2, 18)
        assert cheapest_k(data, k) == sorted(data)[:max(k, 0)]
