import random
import time
import pytest
from gia_trung_vi import median_line, median_v1, median_v2

SOLUTIONS = [median_v1, median_v2]


def slow(a, b):
    data = sorted(a + b)
    k = len(data)
    return data[k // 2] if k % 2 else (data[k // 2 - 1] + data[k // 2]) / 2


@pytest.mark.parametrize("median", SOLUTIONS)
def test_kich_ban_le_va_chan(median):
    assert median([250, 260, 290, 310], [240, 275, 280]) == 275
    assert median([250, 260, 290, 310], [240, 275, 280, 300]) == 277.5


@pytest.mark.parametrize("median", SOLUTIONS)
def test_mot_ben_rong_va_mot_ben_het_som(median):
    assert median([], [270]) == 270
    assert median([100, 200], []) == 150
    assert median([1, 2, 3], [100, 200, 300, 400]) == 100


@pytest.mark.parametrize("median", SOLUTIONS)
def test_ngau_nhien_va_khong_sua(median):
    rng = random.Random(17)
    for _ in range(300):
        a = sorted(rng.randint(150, 400) for _ in range(rng.randint(0, 9)))
        b = sorted(rng.randint(150, 400) for _ in range(rng.randint(0 if a else 1, 9)))
        ca, cb = list(a), list(b)
        assert median(a, b) == slow(a, b) and a == ca and b == cb


def test_dong_hien_thi():
    assert median_line([250, 260, 290, 310], [240, 275, 280]) == "Giá trung vị: 275 nghìn"
    assert median_line([250, 260, 290, 310], [240, 275, 280, 300]) == "Giá trung vị: 277.5 nghìn"
    assert median_line([], []) == "Không có dữ liệu giá"


def test_1000_lan_tren_hai_list_3000():
    rng = random.Random(9)
    a = sorted(rng.randint(150, 450) for _ in range(3000))
    b = sorted(rng.randint(150, 450) for _ in range(3000))
    start = time.perf_counter()
    for _ in range(1000):
        median_line(a, b)
    assert time.perf_counter() - start < 3, "quá chậm"
