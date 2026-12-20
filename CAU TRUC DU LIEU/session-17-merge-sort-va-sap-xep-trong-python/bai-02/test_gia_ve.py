import random
from gia_ve import merge_sort


def test_kich_ban_cua_de():
    prices = [290, 250, 310, 250, 275, 330, 265]
    assert merge_sort(prices) == [250, 250, 265, 275, 290, 310, 330]
    assert prices == [290, 250, 310, 250, 275, 330, 265]


def test_rong_va_mot_phan_tu():
    assert merge_sort([]) == []
    assert merge_sort([300]) == [300]


def test_khong_mat_phan_tu():
    data = [5, 4, 3, 2, 1, 0]
    assert len(merge_sort(data)) == 6


def test_tra_list_moi():
    data = [280]
    result = merge_sort(data)
    result.append(1)
    assert data == [280]


def test_200_list_ngau_nhien():
    rng = random.Random(17)
    for _ in range(200):
        data = [rng.randint(150, 450) for _ in range(rng.randint(0, 15))]
        assert merge_sort(data) == sorted(data)
