import random
from ma_dat_cho import find_duplicate, report


def test_kich_ban_cua_de():
    assert report(["IV2051", "IV3310", "IV2051", "IV4102"]) == "Dòng 3 trùng dòng 1: IV2051"
    assert report(["IV2051", "IV3310", " iv3310", "IV4102", "iv2051 "]) == "Dòng 3 trùng dòng 2: IV3310"
    assert report(["IV2051", "IV3310", "IV4102"]) == "3 mã, không trùng"
    assert report([]) == "0 mã, không trùng"


def test_thu_tu_hai_vi_tri():
    assert find_duplicate(["A1", "B2", "A1"]) == (0, 2)
    assert find_duplicate(["A1", "A1"]) == (0, 1)
    assert find_duplicate(["A1"]) is None


def test_ma_viet_khac_kieu():
    assert find_duplicate(["iv2051", "IV2051"]) == (0, 1)
    assert find_duplicate([" IV9 ", "iv8", "iv9"]) == (0, 2)
    assert find_duplicate(["iv2051", "iv3310"]) is None


def test_ma_lap_lai_gap_som_nhat():
    assert find_duplicate(["A", "B", "C", "B", "A"]) == (1, 3)
    assert find_duplicate(["A", "B", "A", "B"]) == (0, 2)


def test_100000_ma_trong_1_giay():
    import time
    rng = random.Random(21)
    codes = ["IV%06d" % k for k in rng.sample(range(10 ** 6), 100000)]
    start = time.perf_counter()
    assert find_duplicate(codes) is None
    codes.append(codes[77].lower())
    assert find_duplicate(codes) == (77, 100000)
    assert time.perf_counter() - start < 1, "quá chậm: mỗi mã chỉ được tra một lần trong từ điển"
