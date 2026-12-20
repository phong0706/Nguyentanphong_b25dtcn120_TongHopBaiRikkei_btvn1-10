import random
import time
import pytest
from chuyen_vuot_nhau import count_overtakes_v1, count_overtakes_v2, overtake_report

SOLUTIONS = [count_overtakes_v1, count_overtakes_v2]


@pytest.mark.parametrize("count", SOLUTIONS)
def test_kich_ban(count):
    assert count(["11:40", "12:05", "11:55", "12:30", "12:05", "11:50"]) == 6


@pytest.mark.parametrize("count", SOLUTIONS)
def test_bang_nhau_khong_tinh_va_dao_nguoc(count):
    assert count(["11:40", "12:05", "12:05", "13:00"]) == 0
    assert count(["13:00", "12:00", "11:00", "10:00"]) == 6
    assert count([]) == 0 and count(["09:00"]) == 0


@pytest.mark.parametrize("count", SOLUTIONS)
def test_khong_sua_dau_vao_va_ngau_nhien(count):
    rng = random.Random(17)
    for _ in range(100):
        data = ["%02d:%02d" % (rng.randint(10, 13), rng.choice((0, 15, 30, 45))) for _ in range(rng.randint(0, 25))]
        copy = list(data)
        expected = sum(1 for i in range(len(data)) for j in range(i + 1, len(data)) if data[i] > data[j])
        assert count(data) == expected and data == copy


def test_bao_cao():
    assert overtake_report(["11:40", "12:05", "11:55", "12:30", "12:05", "11:50"]) == "Số cặp chuyến vượt nhau: 6 trên 15 cặp"
    assert overtake_report([]) == "Không có chuyến"
    assert overtake_report(["09:00"]) == "Không có cặp chuyến nào vượt nhau"


def test_20000_chuyen_trong_2_giay():
    rng = random.Random(9)
    data = ["%02d:%02d" % (rng.randint(0, 23), rng.randint(0, 59)) for _ in range(20000)]
    start = time.perf_counter()
    line = overtake_report(data)
    assert time.perf_counter() - start < 2, "quá chậm"
    assert line.startswith("Số cặp chuyến vượt nhau:")
