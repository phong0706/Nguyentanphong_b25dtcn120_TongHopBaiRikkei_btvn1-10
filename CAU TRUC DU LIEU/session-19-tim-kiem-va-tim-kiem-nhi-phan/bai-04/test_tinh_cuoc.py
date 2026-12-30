from bisect import bisect_left
from tinh_cuoc import shipping_fee, LIMITS, FEES


def test_kich_ban_cua_de():
    assert [shipping_fee(w) for w in [350, 500, 501, 1000, 2000, 5000, 7200]] == [22000, 22000, 27000, 27000, 33000, 45000, 60000]


def test_dung_nguong():
    for limit, fee in zip(LIMITS, FEES):
        assert shipping_fee(limit) == fee
        assert shipping_fee(limit + 1) != fee


def test_khoi_luong_khong_hop_le():
    assert shipping_fee(0) == "Khối lượng không hợp lệ: 0"
    assert shipping_fee(-50) == "Khối lượng không hợp lệ: -50"


def test_moi_khoi_luong_den_8000g():
    for w in range(1, 8001):
        expected = 22000 if w <= 500 else 27000 if w <= 1000 else 33000 if w <= 2000 else 45000 if w <= 5000 else 60000
        assert shipping_fee(w) == expected
