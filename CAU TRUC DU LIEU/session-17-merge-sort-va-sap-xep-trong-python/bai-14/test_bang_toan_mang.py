import random
import time
import pytest
from bang_toan_mang import merge_schedules_v1, merge_schedules_v2, network_board

SOLUTIONS = [merge_schedules_v1, merge_schedules_v2]
DATA = [[("05:30", "MĐ"), ("09:15", "MĐ"), ("22:00", "MĐ")], [("05:30", "MT"), ("13:00", "MT")],
        [("07:00", "AS"), ("22:00", "AS"), ("23:30", "AS")]]


@pytest.mark.parametrize("merge_all", SOLUTIONS)
def test_kich_ban_va_cung_gio(merge_all):
    assert merge_all(DATA) == [("05:30", "MĐ"), ("05:30", "MT"), ("07:00", "AS"), ("09:15", "MĐ"),
                               ("13:00", "MT"), ("22:00", "MĐ"), ("22:00", "AS"), ("23:30", "AS")]


@pytest.mark.parametrize("merge_all", SOLUTIONS)
def test_bien(merge_all):
    assert merge_all([]) == [] and merge_all([[], []]) == []
    only = [("06:00", "X")]
    result = merge_all([only])
    assert result == only and result is not only


@pytest.mark.parametrize("merge_all", SOLUTIONS)
def test_ngau_nhien_va_khong_sua(merge_all):
    rng = random.Random(17)
    for _ in range(60):
        data = [sorted(("%02d:00" % rng.randint(5, 9), "B%d" % b) for _ in range(rng.randint(0, 4))) for b in range(rng.randint(0, 7))]
        copy = [list(s) for s in data]
        expected = sorted([x for s in data for x in s], key=lambda p: p[0])
        assert merge_all(data) == expected and data == copy


def test_dong_tom_tat():
    assert network_board(DATA) == "Bảng toàn mạng: 8 chuyến, sớm nhất 05:30 (MĐ), muộn nhất 23:30 (AS)"
    assert network_board([]) == "Không có bến" and network_board([[], []]) == "Không có chuyến"


def test_512_ben_trong_2_giay():
    rng = random.Random(9)
    data = [sorted(("%02d:%02d" % (rng.randint(0, 23), rng.randint(0, 59)), "B%03d" % b) for _ in range(200)) for b in range(512)]
    start = time.perf_counter()
    line = network_board(data)
    assert time.perf_counter() - start < 2, "quá chậm"
    assert line.startswith("Bảng toàn mạng: 102400 chuyến")
