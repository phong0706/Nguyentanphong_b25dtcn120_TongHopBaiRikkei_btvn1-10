import random
import time
from bang_xep_hang_buu_ta import Leaderboard


def scenario():
    b = Leaderboard()
    b.update([("BT07", 42), ("BT02", 35), ("BT11", 42), ("BT05", 40), ("BT09", 35)])
    return b


def test_kich_ban_cua_de():
    b = scenario()
    assert b.top(3) == ["BT07", "BT11", "BT05"]
    assert b.update([("BT02", 7), ("BT11", -50), ("BT13", 42), ("BT05", 0)]) == 3
    assert b.entries == [(0, "BT11"), (35, "BT09"), (40, "BT05"), (42, "BT02"), (42, "BT07"), (42, "BT13")]
    assert [b.rank(c) for c in ["BT02", "BT07", "BT13", "BT11"]] == [1, 1, 1, 6]
    assert b.rank("BT99") == "Chưa có bưu tá: BT99"
    assert b.top(3) == ["BT02", "BT07", "BT13"]
    assert b.count_between(35, 42) == 5 and b.count_between(50, 10) == 0


def test_top_cat_qua_nhom_bang_diem():
    b = Leaderboard()
    b.update([("A", 10), ("B", 10), ("C", 12)])
    assert b.top(2) == ["C", "A"]
    assert b.top(10) == ["C", "A", "B"]
    assert Leaderboard().top(3) == [] and b.top(-1) == []


def test_diem_khong_am_va_khong_doi():
    b = Leaderboard()
    assert b.update([("A", -5)]) == 1 and b.score["A"] == 0
    assert b.update([("A", -3), ("A", 0)]) == 0
    assert b.entries == [(0, "A")]


def test_ngau_nhien_so_voi_xep_lai():
    rng = random.Random(19)
    b = Leaderboard()
    for _ in range(200):
        b.update([("BT%02d" % rng.randint(0, 40), rng.randint(-10, 30)) for _ in range(rng.randint(1, 8))])
        ref = sorted(((s, c) for c, s in b.score.items()))
        assert b.entries == ref
        c = rng.choice(list(b.score))
        assert b.rank(c) == 1 + sum(1 for s in b.score.values() if s > b.score[c])
        k = rng.randint(1, 10)
        assert b.top(k) == [c for c, s in sorted(b.score.items(), key=lambda p: (-p[1], p[0]))][:k]


def test_50000_buu_ta_100_lo_trong_2_giay():
    rng = random.Random(19)
    b = Leaderboard()
    b.update([("BT%05d" % k, rng.randint(0, 500)) for k in range(50000)])
    start = time.perf_counter()
    for _ in range(100):
        b.update([("BT%05d" % rng.randint(0, 49999), rng.randint(-5, 20)) for _ in range(500)])
        b.top(10); b.rank("BT00001")
    assert time.perf_counter() - start < 2, "quá chậm (có xếp lại cả bảng không?)"
