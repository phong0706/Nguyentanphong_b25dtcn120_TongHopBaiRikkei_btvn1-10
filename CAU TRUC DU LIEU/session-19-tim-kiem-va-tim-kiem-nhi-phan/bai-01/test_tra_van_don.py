import random
from tra_van_don import find_order, report

CODES = ["GH10021", "GH10047", "GH10052", "GH10088", "GH10113", "GH10160", "GH10194", "GH10230"]


def test_kich_ban_cua_de():
    assert report(CODES, "GH10088") == "GH10088: vị trí 3, 1 bước"
    assert report(CODES, "GH10021") == "GH10021: vị trí 0, 3 bước"
    assert report(CODES, "GH10230") == "GH10230: vị trí 7, 4 bước"
    assert report(CODES, "GH10100") == "GH10100: không có, 3 bước"


def test_rong_va_mot_ma():
    assert find_order([], "GH10021") == (None, 0)
    assert find_order(["GH10021"], "GH10021") == (0, 1)
    assert find_order(["GH10021"], "GH10022") == (None, 1)


def test_moi_ma_deu_tim_thay():
    for i, code in enumerate(CODES):
        assert find_order(CODES, code)[0] == i


def test_so_buoc_dem_ca_lan_tim_thay():
    assert find_order(CODES, "GH10088") == (3, 1)
    assert find_order(CODES, "GH10160") == (5, 2)


def test_1000_ma_ngau_nhien():
    rng = random.Random(19)
    codes = ["GH%05d" % k for k in sorted(rng.sample(range(10000, 99999), 1000))]
    for i, code in enumerate(codes):
        index, steps = find_order(codes, code)
        assert index == i and 1 <= steps <= 10
    assert find_order(codes, "GH99999")[0] is None and find_order(codes, "GH00001")[0] is None
