from dem_don_ai import count_between

TIMES = ["07:05", "07:30", "08:45", "09:15", "10:40"]


def test_khung_giua_buoi():
    assert count_between(TIMES, "07:00", "09:00") == 3


def test_khung_cuoi_buoi():
    assert count_between(TIMES, "08:00", "10:00") == 2


def test_khung_khong_co_don():
    assert count_between(TIMES, "06:00", "07:00") == 0
