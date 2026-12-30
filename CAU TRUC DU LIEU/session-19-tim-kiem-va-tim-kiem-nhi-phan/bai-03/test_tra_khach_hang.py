import random
from tra_khach_hang import find_phone, priority_orders

VIP = ["0901112233", "0912345678", "0938765432", "0977001122"]
ORDERS = [("GH10021", "0901112233"), ("GH10047", "0988888888"), ("GH10052", "0977001122"),
          ("GH10088", "0912345678"), ("GH10113", "0800000000")]


def test_kich_ban_cua_de():
    assert priority_orders(ORDERS, VIP) == ["GH10021", "GH10052", "GH10088"]
    assert find_phone(VIP, "0999999999") is None


def test_rong_va_ngoai_khoang():
    assert find_phone([], "0901112233") is None
    assert priority_orders(ORDERS, []) == []
    assert find_phone(VIP, "0800000000") is None


def test_vi_tri_dau_va_cuoi():
    assert find_phone(VIP, "0901112233") == 0
    assert find_phone(VIP, "0977001122") == 3
    assert priority_orders([("GH1", "0901112233")], VIP) == ["GH1"]


def test_mot_so():
    assert find_phone(["0901112233"], "0901112233") == 0
    assert find_phone(["0901112233"], "0999999999") is None


def test_1000_so_ngau_nhien():
    rng = random.Random(19)
    vip = sorted("09%08d" % k for k in rng.sample(range(10 ** 8), 1000))
    for i, p in enumerate(vip):
        assert find_phone(vip, p) == i
    assert find_phone(vip, "0999999999") is None and find_phone(vip, "0000000000") is None
