import random
import time
from bang_diem_tai_xe import DriverBoard


def make():
    board = DriverBoard()
    board.apply_batch([("TX204", 4.8), ("TX117", 4.9), ("TX309", 4.8), ("TX221", 4.6)])
    return board


def test_lo_dau_va_thu_tu():
    board = DriverBoard()
    assert board.apply_batch([("TX204", 4.8), ("TX117", 4.9), ("TX309", 4.8), ("TX221", 4.6)]) == ["Đã cập nhật 4 tài xế (mới: 4)"]
    assert board.top(4) == ["1. TX117 4.9", "2. TX204 4.8", "3. TX309 4.8", "4. TX221 4.6"]


def test_lo_hai_cap_nhat_them_moi_ma_lap_diem_sai():
    board = make()
    lines = board.apply_batch([("TX221", 4.95), ("TX150", 4.8), ("TX309", 5.2), ("TX117", 4.7), ("TX150", 4.85)])
    assert lines == ["Đã cập nhật 3 tài xế (mới: 1)", "Bỏ qua TX309: điểm 5.2"]
    assert board.top(10) == ["1. TX221 4.95", "2. TX150 4.85", "3. TX204 4.8", "4. TX309 4.8", "5. TX117 4.7"]


def test_hang_va_k_bien():
    board = make()
    assert board.rank_of("TX309") == "TX309 đứng thứ 3/4"
    assert board.rank_of("TX999") == "Không có tài xế TX999"
    assert board.top(0) == [] and board.top(-2) == [] and DriverBoard().top(3) == []
    assert board.apply_batch([]) == ["Đã cập nhật 0 tài xế (mới: 0)"]


def test_khong_xuat_hien_hai_lan():
    board = make()
    for _ in range(3):
        board.apply_batch([("TX204", 3.0), ("TX204", 4.99)])
    assert len(board.top(100)) == 4 and board.rank_of("TX204") == "TX204 đứng thứ 1/4"


def test_50000_tai_xe_100_lo():
    rng = random.Random(17)
    board = DriverBoard()
    truth = {}
    first = [("TX%05d" % k, rng.randint(0, 500) / 100) for k in range(50000)]
    board.apply_batch(first)
    truth.update(first)
    start = time.perf_counter()
    for _ in range(100):
        batch = [("TX%05d" % rng.randint(0, 59999), rng.randint(0, 500) / 100) for _ in range(500)]
        board.apply_batch(batch)
        for code, score in batch:
            truth[code] = score
    assert time.perf_counter() - start < 4, "quá chậm"
    expected = sorted(truth.items(), key=lambda p: (-p[1], p[0]))[:5]
    assert board.top(5) == ["%d. %s %s" % (i + 1, c, s) for i, (c, s) in enumerate(expected)]
