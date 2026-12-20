import random
from giao_nhanh import bubble_sort


def test_kich_ban_don_moi():
    data = [35, 20, 50, 15, 40, 25]
    bubble_sort(data)
    assert data == [15, 20, 25, 35, 40, 50]


def test_phan_tu_lon_nhat_ve_cuoi_sau_luot_1():
    data = [60, 10, 20, 30]
    bubble_sort(data)
    assert data == [10, 20, 30, 60]


def test_gan_xep_xong_dung_som():
    data = [10, 15, 25, 20, 30, 45, 60]
    assert bubble_sort(data) == 2
    assert data == [10, 15, 20, 25, 30, 45, 60]


def test_da_xep_mot_luot_rong_khong_luot():
    assert bubble_sort([5, 10, 15]) == 1
    assert bubble_sort([]) == 0 and bubble_sort([7]) == 0


def test_200_list_ngau_nhien():
    rng = random.Random(16)
    for _ in range(200):
        data = [rng.randint(5, 90) for _ in range(rng.randint(0, 12))]
        expected = sorted(data)
        bubble_sort(data)
        assert data == expected
