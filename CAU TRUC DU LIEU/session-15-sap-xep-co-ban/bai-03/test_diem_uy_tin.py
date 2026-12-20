import random
from diem_uy_tin import insertion_sort


def test_kich_ban():
    data = [78, 92, 85, 64, 97]
    insertion_sort(data)
    assert data == [64, 78, 85, 92, 97]


def test_chen_len_dau_bang():
    data = [61, 70, 84, 90, 55]
    insertion_sort(data)
    assert data == [55, 61, 70, 84, 90]


def test_giu_du_phan_tu():
    data = [40, 30, 20, 10]
    insertion_sort(data)
    assert data == [10, 20, 30, 40]


def test_bien_va_tra_ve_none():
    for data, expected in (([], []), ([50], [50]), ([80, 80, 75], [75, 80, 80])):
        assert insertion_sort(data) is None
        assert data == expected


def test_200_list_ngau_nhien():
    rng = random.Random(17)
    for _ in range(200):
        data = [rng.randint(0, 100) for _ in range(rng.randint(0, 12))]
        expected = sorted(data)
        insertion_sort(data)
        assert data == expected
