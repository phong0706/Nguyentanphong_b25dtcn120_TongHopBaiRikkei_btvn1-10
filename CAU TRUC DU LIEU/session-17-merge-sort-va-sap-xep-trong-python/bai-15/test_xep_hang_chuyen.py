from xep_hang_chuyen import rank_trips


def test_da_xep_san():
    data = [("FT108", "06:30", 290, 4.9), ("FT102", "07:00", 310, 4.8), ("FT110", "10:00", 275, 4.6)]
    assert rank_trips(data) == data


def test_ba_chuyen_lon_xon():
    data = [("FT110", "10:00", 300, 4.6), ("FT108", "06:30", 250, 4.9), ("FT102", "07:00", 280, 4.8)]
    assert [t[0] for t in rank_trips(data)] == ["FT108", "FT102", "FT110"]


def test_mot_chuyen():
    assert rank_trips([("FT101", "05:30", 250, 4.8)]) == [("FT101", "05:30", 250, 4.8)]
