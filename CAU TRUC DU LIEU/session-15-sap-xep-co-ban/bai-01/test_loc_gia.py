import random
from loc_gia import selection_sort


def test_kich_ban_cua_de():
    prices = [259, 99, 149, 389, 129, 99, 459, 75]
    selection_sort(prices)
    assert prices == [75, 99, 99, 129, 149, 259, 389, 459]


def test_gia_thap_nhat_nam_cuoi():
    prices = [120, 150, 180, 90]
    selection_sort(prices)
    assert prices == [90, 120, 150, 180]


def test_sap_xep_tai_cho_tra_ve_none():
    prices = [30, 10, 20]
    assert selection_sort(prices) is None
    assert prices == [10, 20, 30]


def test_rong_mot_phan_tu_va_gia_trung():
    for data, expected in (([], []), ([50], [50]), ([20, 10, 20, 5], [5, 10, 20, 20])):
        selection_sort(data)
        assert data == expected


def test_200_list_ngau_nhien():
    rng = random.Random(15)
    for _ in range(200):
        data = [rng.randint(1, 500) for _ in range(rng.randint(0, 12))]
        expected = sorted(data)
        selection_sort(data)
        assert data == expected
