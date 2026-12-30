import random
from nap_ma import add_code, has_code


def test_kich_ban_cua_de():
    codes = ["GH10021", "GH10047", "GH10088", "GH10160"]
    assert [add_code(codes, c) for c in ["GH10052", "GH10199", "GH10047", "GH10005"]] == [True, True, False, True]
    assert codes == ["GH10005", "GH10021", "GH10047", "GH10052", "GH10088", "GH10160", "GH10199"]
    assert [has_code(codes, c) for c in ["GH10052", "GH10005", "GH10047", "GH10100"]] == [True, True, True, False]


def test_list_rong_va_chen_dau_cuoi():
    codes = []
    assert add_code(codes, "GH20000") is True and codes == ["GH20000"]
    assert add_code(codes, "GH10000") is True and add_code(codes, "GH30000") is True
    assert codes == ["GH10000", "GH20000", "GH30000"]


def test_khong_them_trung():
    codes = ["GH10021"]
    assert add_code(codes, "GH10021") is False
    assert codes == ["GH10021"]


def test_500_ma_ngau_nhien_giu_tang_dan():
    rng = random.Random(19)
    codes, seen = [], set()
    for _ in range(500):
        c = "GH%05d" % rng.randint(10000, 10600)
        assert add_code(codes, c) is (c not in seen)
        seen.add(c)
    assert codes == sorted(seen)
    assert all(has_code(codes, c) for c in seen)
