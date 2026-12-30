import random
from bisect import bisect_left
from don_cua_khach import insert_position, orders_of

ORDERS = [("KH01", "GH10021"), ("KH03", "GH10047"), ("KH03", "GH10052"), ("KH03", "GH10088"),
          ("KH05", "GH10113"), ("KH07", "GH10160"), ("KH07", "GH10194")]


def test_kich_ban_cua_de():
    assert orders_of(ORDERS, "KH03") == ["GH10047", "GH10052", "GH10088"]
    assert orders_of(ORDERS, "KH01") == ["GH10021"]
    assert orders_of(ORDERS, "KH04") == []
    assert orders_of(ORDERS, "KH07") == ["GH10160", "GH10194"]


def test_vi_tri_chen_khi_trung():
    keys = [o[0] for o in ORDERS]
    assert insert_position(keys, "KH03") == 1
    assert insert_position(keys, "KH07") == 5
    assert insert_position(keys, "KH09") == 7


def test_bien():
    assert orders_of([], "KH01") == []
    assert orders_of(ORDERS, "KH00") == [] and orders_of(ORDERS, "KH99") == []
    assert orders_of([("KH01", "A")], "KH01") == ["A"]


def test_ngau_nhien_so_voi_bisect():
    rng = random.Random(19)
    for _ in range(200):
        keys = sorted("KH%02d" % rng.randint(0, 20) for _ in range(rng.randint(0, 30)))
        orders = [(k, "GH%05d" % i) for i, k in enumerate(keys)]
        c = "KH%02d" % rng.randint(0, 21)
        assert insert_position(keys, c) == bisect_left(keys, c)
        assert orders_of(orders, c) == [d for k, d in orders if k == c]
