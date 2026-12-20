import random
import time
from thi_dua_tai_xe import board, rank_drivers, valid_drivers

DRIVERS = [("TX204", "Minh", 52, 4.8), ("TX117", "Khang", 61, 4.9), ("TX309", "Long", 48, 4.8),
           ("TX150", "Minh", 52, 4.8), ("TX221", "Tâm", 40, 4.6), ("TX098", "Hưng", 61, 4.9)]


def test_thi_dua_ba_tieu_chi():
    assert rank_drivers(DRIVERS, "thi đua") == ["TX098", "TX117", "TX150", "TX204", "TX309", "TX221"]


def test_danh_ba_ten_giam_cung_ten_ma_tang():
    assert rank_drivers(DRIVERS, "danh bạ") == ["TX221", "TX150", "TX204", "TX309", "TX117", "TX098"]


def test_dong_hien_thi_va_quy_tac_sai():
    assert board(DRIVERS, " THI ĐUA ", 2) == ["1. TX098 Hưng 4.9 điểm, 61 chuyến", "2. TX117 Khang 4.9 điểm, 61 chuyến"]
    assert board(DRIVERS, "doanh thu", 3) == ["Quy tắc không hợp lệ: doanh thu"]


def test_ban_ghi_loi_va_k_bien():
    data = DRIVERS + [("TX999", "Phúc", 30, 5.5), ("TX888", "Quân", -2, 4.0)]
    good, skipped = valid_drivers(data)
    assert len(good) == 6 and skipped == ["Bỏ qua TX999: điểm 5.5", "Bỏ qua TX888: số chuyến -2"]
    assert board(data, "thi đua", 0) == skipped
    assert len(board(data, "thi đua", 99)) == 8


def test_khong_sua_dau_vao():
    data = list(DRIVERS)
    rank_drivers(data, "danh bạ")
    board(data, "thi đua", 3)
    assert data == DRIVERS


def test_5000_tai_xe():
    rng = random.Random(17)
    data = [("TX%04d" % k, rng.choice(["An", "Long", "Minh", "Tâm"]), rng.randint(0, 80), rng.randint(30, 50) / 10) for k in range(5000)]
    start = time.perf_counter()
    codes = rank_drivers(data, "danh bạ")
    assert time.perf_counter() - start < 1, "quá chậm"
    expected = [d[0] for d in sorted(data, key=lambda d: (tuple(-ord(c) for c in d[1]), d[0]))]
    assert codes == expected
