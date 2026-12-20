import random
from chuyen_re_nhat import cheapest, merge_sort_by

TRIPS = [("05:30", 250, "FT101"), ("06:30", 290, "FT108"), ("07:00", 310, "FT102"),
         ("09:15", 250, "FT103"), ("10:00", 275, "FT110"), ("13:00", 290, "FT105")]


def test_ba_chuyen_re_nhat():
    assert cheapest(TRIPS, 3) == ["FT101", "FT103", "FT110"]


def test_cung_gia_chuyen_som_truoc():
    assert cheapest(TRIPS, 6) == ["FT101", "FT103", "FT110", "FT108", "FT105", "FT102"]


def test_k_khong_duong():
    assert cheapest(TRIPS, 0) == [] and cheapest(TRIPS, -1) == [] and cheapest([], 3) == []


def test_k_lon_hon_so_chuyen():
    assert len(cheapest(TRIPS, 10)) == 6


def test_on_dinh_ngau_nhien():
    rng = random.Random(17)
    for _ in range(200):
        data = [(k, rng.randint(1, 4)) for k in range(rng.randint(0, 12))]
        assert merge_sort_by(data, lambda t: t[1]) == sorted(data, key=lambda t: t[1])
