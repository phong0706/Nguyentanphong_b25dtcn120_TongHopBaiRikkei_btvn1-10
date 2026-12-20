import random
from dem_so_sanh import selection_sort_dem, bubble_sort_dem, insertion_sort_dem

FUNCS = (selection_sort_dem, bubble_sort_dem, insertion_sort_dem)


def test_van_xep_dung():
    rng = random.Random(4)
    for _ in range(100):
        data = [rng.randint(1, 50) for _ in range(rng.randint(0, 10))]
        for func in FUNCS:
            copy = data[:]
            func(copy)
            assert copy == sorted(data)


def test_selection_luon_n_n_tru_1_chia_2():
    for data in ([12, 18, 25, 31, 40], [40, 31, 25, 18, 12], list(range(100))):
        n = len(data)
        assert selection_sort_dem(data[:]) == n * (n - 1) // 2


def test_da_xep_n_tru_1():
    data = list(range(100))
    assert bubble_sort_dem(data[:]) == 99
    assert insertion_sort_dem(data[:]) == 99


def test_xep_nguoc_n_n_tru_1_chia_2():
    data = list(range(100, 0, -1))
    assert bubble_sort_dem(data[:]) == 4950
    assert insertion_sort_dem(data[:]) == 4950


def test_gan_xep_xong():
    assert bubble_sort_dem([12, 25, 18, 31, 40]) == 7
    assert insertion_sort_dem([12, 25, 18, 31, 40]) == 5
    assert insertion_sort_dem([]) == 0 and bubble_sort_dem([7]) == 0
