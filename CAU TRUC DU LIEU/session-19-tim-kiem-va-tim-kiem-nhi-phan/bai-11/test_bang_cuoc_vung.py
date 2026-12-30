import random
import time
from bang_cuoc_vung import TABLES, table_error, quote, quote_many


def test_kich_ban_cua_de():
    orders = [("GH101", "Nội thành", 500), ("GH102", " ngoại thành ", 3000), ("GH103", "liên tỉnh", 3001),
              ("GH104", "LIÊN TỈNH", 120), ("GH105", "hải đảo", 800), ("GH106", "nội thành", 0)]
    assert quote_many(orders, TABLES) == [
        "GH101 | nội thành | 500 g | 22000", "GH102 | ngoại thành | 3000 g | 42000",
        "GH103 | liên tỉnh | 3001 g | 68000", "GH104 | liên tỉnh | 120 g | 32000",
        "GH105 | lỗi: Vùng không hợp lệ: hải đảo", "GH106 | lỗi: Khối lượng không hợp lệ: 0", "Tổng cước: 164000"]


def test_dung_nguong_moi_vung():
    for zone, (limits, fees) in TABLES.items():
        for limit, fee in zip(limits, fees):
            assert quote(zone, limit, TABLES) == fee
            assert quote(zone, limit + 1, TABLES) != fee
        assert quote(zone, limits[-1] + 1, TABLES) == fees[-1]


def test_bang_loi():
    assert table_error([500, 500], [1, 2, 3]) == "ngưỡng phải dương và tăng dần"
    assert table_error([0, 500], [1, 2, 3]) == "ngưỡng phải dương và tăng dần"
    assert table_error([500, 1000], [1, 2]) == "số mức cước phải nhiều hơn số ngưỡng một"
    assert table_error([], [9]) is None
    assert quote("nội thành", 700, {"nội thành": ([500, 500, 2000], [1, 2, 3, 4])}) == "Bảng cước lỗi (nội thành): ngưỡng phải dương và tăng dần"


def test_rong_va_khong_sua_bang():
    snapshot = {k: (list(v[0]), list(v[1])) for k, v in TABLES.items()}
    assert quote_many([], TABLES) == ["Tổng cước: 0"]
    quote("nội thành", 100, TABLES)
    assert {k: (list(v[0]), list(v[1])) for k, v in TABLES.items()} == snapshot


def test_100000_don_trong_2_giay():
    rng = random.Random(19)
    zones = list(TABLES)
    orders = [("GH%06d" % k, rng.choice(zones), rng.randint(1, 8000)) for k in range(100000)]
    start = time.perf_counter()
    lines = quote_many(orders, TABLES)
    assert time.perf_counter() - start < 2, "quá chậm"
    expected = 0
    for _, z, w in orders:
        limits, fees = TABLES[z]
        expected += fees[sum(1 for x in limits if x < w)]
    assert lines[-1] == f"Tổng cước: {expected}"
