import random
from bang_don import delivery_board, summary


def test_ma_di_cung_thoi_gian():
    codes, minutes = delivery_board(["A", "B", "C", "D", "E"], [42, 18, 35, 12, 27])
    assert codes == ["D", "B", "E", "C", "A"]
    assert minutes == [12, 18, 27, 35, 42]


def test_khong_sua_du_lieu_goc():
    codes, minutes = ["A", "B", "C"], [30, 10, 20]
    delivery_board(codes, minutes)
    assert codes == ["A", "B", "C"] and minutes == [30, 10, 20]


def test_tom_tat():
    assert summary(["A", "B", "C"], [30, 10, 20]) == "Gần nhất: B (10 phút) | Xa nhất: A (30 phút)"
    assert summary(["X"], [15]) == "Gần nhất: X (15 phút) | Xa nhất: X (15 phút)"


def test_khong_co_don():
    assert summary([], []) == "Không có đơn"
    assert delivery_board([], []) == ([], [])


def test_300_bang_ngau_nhien():
    rng = random.Random(5)
    for _ in range(300):
        size = rng.randint(0, 10)
        codes = ["LZ%03d" % k for k in range(size)]
        minutes = rng.sample(range(5, 200), size)
        out_codes, out_minutes = delivery_board(codes, minutes)
        assert out_minutes == sorted(minutes)
        assert all(minutes[codes.index(c)] == m for c, m in zip(out_codes, out_minutes))
