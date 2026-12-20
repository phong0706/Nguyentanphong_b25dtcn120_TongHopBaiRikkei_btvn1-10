import random
from dem_so_sanh import merge_dem, merge_sort_dem


def test_merge_dem_kich_ban_lesson():
    assert merge_dem([10, 14, 29], [13, 37]) == ([10, 13, 14, 29, 37], 4)


def test_merge_dem_lay_ben_phai_cung_dem():
    assert merge_dem([5, 6], [1, 2, 3]) == ([1, 2, 3, 5, 6], 3)


def test_merge_sort_dem_5_chuyen():
    assert merge_sort_dem([290, 250, 310, 250, 275]) == ([250, 250, 275, 290, 310], 8)


def test_rong_va_mot_phan_tu():
    assert merge_sort_dem([]) == ([], 0)
    assert merge_sort_dem([300]) == ([300], 0)


def test_so_dem_du_lieu_lon():
    expected = {1000: 8711, 2000: 19406, 4000: 42768}
    for size, dem in expected.items():
        data = random.Random(17).sample(range(10 * size), size)
        result, count = merge_sort_dem(data)
        assert result == sorted(data) and count == dem
