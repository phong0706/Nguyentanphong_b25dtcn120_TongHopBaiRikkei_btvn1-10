import random
import sys
from tim_de_quy import search_rec, search_rec_count, search_slice, max_calls

CODES = ["GH10021", "GH10047", "GH10052", "GH10088", "GH10113", "GH10160", "GH10194", "GH10230"]


def test_kich_ban_cua_de():
    assert [search_rec(CODES, c) for c in ["GH10230", "GH10021", "GH10100"]] == [7, 0, None]
    assert [search_slice(CODES, c) for c in ["GH10230", "GH10021", "GH10100"]] == [7, 0, None]
    assert search_rec_count(CODES, "GH10230") == (7, 4) and search_rec_count(CODES, "GH10100") == (None, 4)


def test_moi_vi_tri_ban_cat():
    for i, c in enumerate(CODES):
        assert search_slice(CODES, c) == i and search_rec(CODES, c) == i


def test_rong_va_mot_phan_tu():
    assert search_rec([], "GH1") is None and search_slice([], "GH1") is None
    assert search_rec_count([], "GH1") == (None, 1)
    assert search_rec(["GH1"], "GH1") == 0 and search_slice(["GH1"], "GH1") == 0


def test_so_lan_goi_khong_vuot_max_calls():
    rng = random.Random(19)
    for n in (0, 1, 2, 7, 8, 100, 1000):
        a = sorted(rng.sample(range(10 * n + 10), n))
        for x in range(-1, 10 * n + 11, max(1, n // 10)):
            idx, calls = search_rec_count(a, x)
            assert calls <= max_calls(n)
            assert idx == (a.index(x) if x in a else None)


def test_mot_trieu_ma_khong_vuot_gioi_han_de_quy():
    big = list(range(1000000))
    assert sys.getrecursionlimit() >= 100
    assert search_rec(big, 999999) == 999999 and search_rec(big, -5) is None
    assert search_rec_count(big, 10 ** 7)[1] <= max_calls(len(big)) == 21
