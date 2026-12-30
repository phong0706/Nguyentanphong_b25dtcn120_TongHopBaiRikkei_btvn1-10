import random
import time
from so_ke_hang import ShelfIndex


def build(codes):
    s = ShelfIndex()
    for c in codes:
        s.add(c)
    return s


def test_kich_ban_cua_de():
    s = ShelfIndex()
    assert [s.add(c) for c in ["GH10088", "gh10021", "GH10230", "GH10047", " GH10088 ", "", "GH10160"]] == [True, True, True, True, False, False, True]
    assert s.codes == ["GH10021", "GH10047", "GH10088", "GH10160", "GH10230"]
    assert (s.remove("GH10047"), s.remove("GH10047")) == (True, False)
    assert s.contains("gh10160") and s.rank("GH10100") == 2
    assert s.count_range("GH10021", "gh10160") == 3
    assert s.count_range("GH10200", "GH10100") == "Khoảng mã không hợp lệ: GH10200 - GH10100"


def test_bien_rong():
    s = ShelfIndex()
    assert not s.contains("GH1") and s.rank("GH1") == 0 and s.count_range("GH0", "GH9") == 0
    assert s.remove("GH1") is False


def test_hai_dau_khoang():
    s = build(["GH10", "GH20", "GH30", "GH40"])
    assert s.count_range("GH20", "GH30") == 2
    assert s.count_range("GH21", "GH29") == 0
    assert s.count_range("GH20", "GH20") == 1
    assert s.rank("GH20") == 1 and s.rank("GH99") == 4


def test_ngau_nhien_so_voi_set():
    rng = random.Random(19)
    s, model = ShelfIndex(), set()
    for _ in range(3000):
        c = "GH%04d" % rng.randint(0, 500)
        if rng.random() < 0.6:
            assert s.add(c) == (c not in model); model.add(c)
        else:
            assert s.remove(c) == (c in model); model.discard(c)
    assert s.codes == sorted(model)
    a, b = sorted(["GH%04d" % rng.randint(0, 500) for _ in range(2)])
    assert s.count_range(a, b) == sum(1 for c in model if a <= c <= b)


def test_100000_thao_tac_trong_2_giay():
    rng = random.Random(19)
    s = ShelfIndex()
    start = time.perf_counter()
    for k in range(100000):
        c = "GH%06d" % rng.randint(0, 200000)
        r = rng.random()
        if r < 0.5:
            s.add(c)
        elif r < 0.7:
            s.remove(c)
        elif r < 0.9:
            s.contains(c)
        else:
            s.count_range(c, "GH%06d" % (int(c[2:]) + 5000))
    assert time.perf_counter() - start < 2, "quá chậm"
    assert s.codes == sorted(set(s.codes))
