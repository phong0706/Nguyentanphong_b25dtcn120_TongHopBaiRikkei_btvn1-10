import random
import time
import pytest
from gia_tham_chieu import kth_cheapest_v1, kth_cheapest_v2, reference_line

BOTH = (kth_cheapest_v1, kth_cheapest_v2)


@pytest.mark.parametrize("func", BOTH)
def test_dung_va_tinh_ca_gia_trung(func):
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    assert [func(prices, k) for k in (1, 2, 3, 4, 9)] == [75, 99, 99, 129, 459]


@pytest.mark.parametrize("func", BOTH)
def test_khong_sua_list_goc(func):
    prices = [30, 10, 20]
    func(prices, 2)
    assert prices == [30, 10, 20]


@pytest.mark.parametrize("func", BOTH)
def test_ngau_nhien(func):
    rng = random.Random(13)
    for _ in range(200):
        data = [rng.randint(1, 60) for _ in range(rng.randint(1, 15))]
        k = rng.randint(1, len(data))
        assert func(data, k) == sorted(data)[k - 1]


def test_dong_hien_thi():
    assert reference_line([259, 99, 149], 2) == "Giá thấp thứ 2: 149 nghìn"
    assert reference_line([259, 99, 149], 0) == "k phải từ 1 đến 3"
    assert reference_line([259, 99, 149], 4) == "k phải từ 1 đến 3"
    assert reference_line([], 1) == "Không có sản phẩm"


def test_5000_san_pham_100_lan():
    rng = random.Random(14)
    prices = [rng.randint(10, 9000) for _ in range(5000)]
    start = time.perf_counter()
    for _ in range(100):
        line = reference_line(prices, 3)
    assert time.perf_counter() - start < 2, "giải pháp dùng cho hiển thị quá chậm"
    assert line == "Giá thấp thứ 3: %d nghìn" % sorted(prices)[2]
