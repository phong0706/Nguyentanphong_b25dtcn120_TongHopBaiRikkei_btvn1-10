from sap_xep_chuyen import by_price, by_rating

TRIPS = [("FT105", "13:00", 290, 4.6), ("FT103", "09:15", 250, 4.6), ("FT102", "07:00", 310, 4.8),
         ("FT108", "06:30", 290, 4.9), ("FT101", "05:30", 250, 4.8), ("FT110", "10:00", 275, 4.6)]


def names(trips):
    return [t[0] for t in trips]


def test_gia_tang_cung_gia_gio_som():
    assert names(by_price(list(TRIPS))) == ["FT101", "FT103", "FT110", "FT108", "FT105", "FT102"]


def test_danh_gia_giam_cung_diem_gia_thap():
    assert names(by_rating(list(TRIPS))) == ["FT108", "FT101", "FT102", "FT103", "FT110", "FT105"]


def test_khong_sua_list_vao():
    trips = list(TRIPS)
    by_price(trips)
    by_rating(trips)
    assert trips == TRIPS


def test_list_rong_va_mot_chuyen():
    assert by_price([]) == [] and by_rating([]) == []
    assert by_price([TRIPS[0]]) == [TRIPS[0]]
