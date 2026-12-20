import random
import time
import pytest
from top_ban_chay import TopSellers


def test_ghi_va_top():
    board = TopSellers(2)
    assert board.record("A", 2) == "Đã ghi A +2 (tổng 2)"
    board.record("B", 5)
    board.record("A", 4)
    assert board.top() == ["1. A: 6 đã bán", "2. B: 5 đã bán"]


def test_so_luong_sai_va_k_sai():
    board = TopSellers(2)
    assert board.record("A", 0) == "Số lượng không hợp lệ: 0"
    assert board.record("A", -1) == "Số lượng không hợp lệ: -1"
    assert board.record("A", 1.5) == "Số lượng không hợp lệ: 1.5"
    assert board.top() == [] and board.rank("A") == "Chưa có A"
    with pytest.raises(ValueError):
        TopSellers(0)


def test_bang_nhau_theo_ma_va_roi_top_quay_lai():
    board = TopSellers(2)
    for code, qty in (("C", 3), ("B", 3), ("A", 3)):
        board.record(code, qty)
    assert board.top() == ["1. A: 3 đã bán", "2. B: 3 đã bán"]
    assert board.rank("C") == "C ngoài top 2 (tổng 3)"
    board.record("C", 1)
    assert board.top() == ["1. C: 4 đã bán", "2. A: 3 đã bán"]
    assert board.rank("C") == "C đang ở top 1"


def test_khong_trung_trong_top():
    board = TopSellers(3)
    for _ in range(5):
        board.record("A", 1)
    assert board.top() == ["1. A: 5 đã bán"]


def test_100000_don():
    rng = random.Random(18)
    board = TopSellers(10)
    totals = {}
    start = time.perf_counter()
    for _ in range(100000):
        code = "SP%04d" % rng.randint(0, 4999)
        qty = rng.randint(1, 3)
        board.record(code, qty)
        totals[code] = totals.get(code, 0) + qty
    assert time.perf_counter() - start < 3, "quá chậm"
    best = sorted(totals.items(), key=lambda p: (-p[1], p[0]))[:10]
    assert board.top() == ["%d. %s: %d đã bán" % (i + 1, c, t) for i, (c, t) in enumerate(best)]
