import random
from sinh_du_lieu import count_failures, describe, make_cases, random_case


def test_kich_ban_cua_de():
    assert make_cases(1, 3) == [([1, 9], 4, 4), ([0, 1, 3, 6, 7, 7, 7], 6, 9), ([], 7, 8)]
    cases = make_cases(1, 200)
    assert describe(cases) == "200 bộ: 26 rỗng, 108 có giá trùng, 63 có giá bằng high, 0 không hợp lệ"
    assert count_failures(cases) == 63


def test_moi_bo_deu_hop_le():
    rng = random.Random(5)
    for _ in range(500):
        prices, low, high = random_case(rng)
        assert 0 <= len(prices) <= 8
        assert all(0 <= price <= 9 for price in prices), "giá phải từ 0 đến 9"
        assert prices == sorted(prices), "danh sách giá phải đã xếp tăng dần"
        assert 0 <= low <= high <= 9, "phải có low <= high"


def test_du_cac_truong_hop_bien_xuat_hien():
    cases = make_cases(23, 300)
    assert any(not prices for prices, low, high in cases)
    assert any(len(prices) == 8 for prices, low, high in cases)
    assert any(low == high for prices, low, high in cases)
    assert any(high in prices for prices, low, high in cases)
    assert {low for prices, low, high in cases} == set(range(10))


def test_cung_hat_giong_cung_du_lieu():
    assert make_cases(7, 50) == make_cases(7, 50)
    assert make_cases(7, 50) != make_cases(8, 50)
    assert make_cases(7, 50)[:20] == make_cases(7, 20)


def test_chi_dung_rng_duoc_truyen_vao():
    random.seed(1)
    first = random_case(random.Random(3))
    random.seed(999)
    second = random_case(random.Random(3))
    assert first == second, "random_case không được dùng random của module"


def test_so_bo_va_bang_rong():
    assert make_cases(1, 0) == []
    assert len(make_cases(1, 37)) == 37
