import random
import time
from xep_hang_shop import SellerRanking


def make(pairs):
    ranking = SellerRanking()
    for code, rating in pairs:
        ranking.add(code, rating)
    return ranking


def test_thong_bao_va_thu_tu():
    ranking = SellerRanking()
    assert ranking.add("SL101", 4.6) == "Đã thêm SL101: 4.6 sao"
    assert ranking.add("SL102", 4.9) == "Đã thêm SL102: 4.9 sao"
    assert ranking.top(2) == ["1. SL102 4.9 sao", "2. SL101 4.6 sao"]


def test_ma_va_diem_khong_hop_le_trung():
    ranking = make([("SL101", 4.6)])
    assert ranking.add(" sl101 ", 3.0) == "Shop đã có: SL101"
    assert ranking.add("SL1A4", 4.0) == "Mã không hợp lệ: SL1A4"
    assert ranking.add("SL10", 4.0) == "Mã không hợp lệ: SL10"
    assert ranking.add("SL104", 5.3) == "Điểm không hợp lệ: 5.3"
    assert ranking.add("SL105", -1) == "Điểm không hợp lệ: -1"
    assert ranking.top(10) == ["1. SL101 4.6 sao"]


def test_cung_diem_ma_nho_truoc():
    ranking = make([("SL109", 4.6), ("SL101", 4.6), ("SL105", 4.6)])
    assert ranking.top(3) == ["1. SL101 4.6 sao", "2. SL105 4.6 sao", "3. SL109 4.6 sao"]


def test_cap_nhat_doi_vi_tri():
    ranking = make([("SL101", 4.6), ("SL102", 4.9), ("SL103", 3.0)])
    assert ranking.update("SL103", 5.0) == "Đã cập nhật SL103: 3.0 -> 5.0 sao"
    assert ranking.rank_of("SL103") == "SL103 đứng thứ 1/3"
    assert ranking.update("SL102", 1.0).startswith("Đã cập nhật")
    assert ranking.top(5) == ["1. SL103 5.0 sao", "2. SL101 4.6 sao", "3. SL102 1.0 sao"]
    assert ranking.update("SL999", 4.0) == "Không có shop SL999"
    assert ranking.update("SL101", 7) == "Điểm không hợp lệ: 7"


def test_k_bien():
    ranking = make([("SL101", 4.6)])
    assert ranking.top(0) == [] and ranking.top(-3) == []
    assert SellerRanking().top(5) == []
    assert ranking.rank_of("SL777") == "Không có shop SL777"


def test_2000_shop_va_2000_cap_nhat():
    rng = random.Random(9)
    ranking = SellerRanking()
    start = time.perf_counter()
    ratings = {}
    for k in range(2000):
        ratings["SL%03d" % (k % 1000)] = None
    codes = ["SL%03d" % k for k in range(1000)]
    for code in codes:
        r = rng.randint(0, 50) / 10
        ranking.add(code, r)
        ratings[code] = r
    for _ in range(2000):
        code = rng.choice(codes)
        r = rng.randint(0, 50) / 10
        ranking.update(code, r)
        ratings[code] = r
    assert time.perf_counter() - start < 3, "quá chậm"
    expected = sorted(ratings.items(), key=lambda p: (-p[1], p[0]))[:5]
    assert ranking.top(5) == ["%d. %s %s sao" % (i + 1, c, r) for i, (c, r) in enumerate(expected)]
    assert len(ranking.top(5000)) == 1000
