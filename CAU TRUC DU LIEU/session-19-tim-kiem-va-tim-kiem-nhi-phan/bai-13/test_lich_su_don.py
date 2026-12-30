import random
import time
from lich_su_don import lower_bound, upper_bound, orders_of, orders_in_period, summary

ORDERS = [
    {"khach": "KH01", "luc": "2026-12-01 08:10", "ma": "GH501"},
    {"khach": "KH03", "luc": "2026-11-28 14:00", "ma": "GH322"},
    {"khach": "KH03", "luc": "2026-12-01 09:30", "ma": "GH507"},
    {"khach": "KH03", "luc": "2026-12-02 10:05", "ma": "GH611"},
    {"khach": "KH05", "luc": "2026-12-02 07:45", "ma": "GH605"},
    {"khach": "KH07", "luc": "2026-11-30 16:20", "ma": "GH455"},
    {"khach": "KH07", "luc": "2026-12-02 11:00", "ma": "GH620"},
]


def test_kich_ban_cua_de():
    assert summary(ORDERS, "KH03") == "KH03: 3 đơn, đầu tiên GH322, gần nhất GH611"
    assert summary(ORDERS, "KH07") == "KH07: 2 đơn, đầu tiên GH455, gần nhất GH620"
    assert summary(ORDERS, "KH04") == "KH04: không có đơn"
    assert orders_in_period(ORDERS, "KH03", "2026-12-01 00:00", "2026-12-02 10:05") == ["GH507"]
    assert orders_in_period(ORDERS, "KH03", "2026-12-01 00:00", "2026-12-03 00:00") == ["GH507", "GH611"]


def test_bien_ma_khach():
    assert orders_of(ORDERS, "KH00") == [] and orders_of(ORDERS, "KH09") == []
    assert orders_of(ORDERS, "KH01") == ["GH501"]
    assert orders_of([], "KH01") == []


def test_lower_upper_bound():
    k = lambda o: o["khach"]
    assert (lower_bound(ORDERS, k, "KH03"), upper_bound(ORDERS, k, "KH03")) == (1, 4)
    assert (lower_bound(ORDERS, k, "KH04"), upper_bound(ORDERS, k, "KH04")) == (4, 4)
    assert (lower_bound(ORDERS, k, "KH09"), upper_bound(ORDERS, k, "KH09")) == (7, 7)
    assert lower_bound([], k, "KH01") == 0


def test_khoang_sai_va_khong_sua():
    snapshot = [dict(o) for o in ORDERS]
    assert orders_in_period(ORDERS, "KH03", "2026-12-03", "2026-12-01") == "Khoảng thời gian không hợp lệ: 2026-12-03 - 2026-12-01"
    assert orders_in_period(ORDERS, "KH03", "2026-12-01 09:30", "2026-12-01 09:30") == []
    assert ORDERS == snapshot


def test_200000_don_20000_luot_trong_2_giay():
    rng = random.Random(19)
    orders = sorted(({"khach": "KH%05d" % rng.randint(0, 20000), "luc": "2026-12-%02d %02d:00" % (rng.randint(1, 28), rng.randint(0, 23)),
                      "ma": "GH%06d" % k} for k in range(200000)), key=lambda o: (o["khach"], o["luc"]))
    queries = ["KH%05d" % rng.randint(0, 20001) for _ in range(20000)]
    calls = [0]
    start = time.perf_counter()
    results = [orders_of(orders, c) for c in queries]
    assert time.perf_counter() - start < 2, "quá chậm (có duyệt cả list không?)"
    c = queries[0]
    assert results[0] == [o["ma"] for o in orders if o["khach"] == c]
