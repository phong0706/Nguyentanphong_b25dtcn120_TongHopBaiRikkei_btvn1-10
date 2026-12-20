import random
import time
import pytest
from gia_trung import duplicated_prices_v1, duplicated_prices_v2, report

BOTH = (duplicated_prices_v1, duplicated_prices_v2)


@pytest.mark.parametrize("func", BOTH)
def test_vi_du(func):
    assert func([149, 99, 259, 99, 389, 149, 75, 99, 459]) == [99, 149]


@pytest.mark.parametrize("func", BOTH)
def test_bien(func):
    assert func([]) == [] and func([5]) == [] and func([3, 1, 2]) == []
    assert func([7, 7, 7, 7]) == [7]


@pytest.mark.parametrize("func", BOTH)
def test_khong_sua_va_ngau_nhien(func):
    rng = random.Random(14)
    for _ in range(200):
        data = [rng.randint(1, 20) for _ in range(rng.randint(0, 15))]
        snapshot = data[:]
        expected = sorted({x for x in data if data.count(x) > 1})
        assert func(data) == expected and data == snapshot


def test_bao_cao():
    assert report([149, 99, 259, 99, 149]) == "Giá bị trùng: 99, 149"
    assert report([1, 2]) == "Không có giá trùng" and report([]) == "Không có giá trùng"


def test_2000_gia_da_xep():
    prices = list(range(2000)) + [1999]
    start = time.perf_counter()
    for _ in range(50):
        line = report(prices)
    assert time.perf_counter() - start < 1, "giải pháp dùng cho báo cáo quá chậm với lô đã xếp"
    assert line == "Giá bị trùng: 1999"
