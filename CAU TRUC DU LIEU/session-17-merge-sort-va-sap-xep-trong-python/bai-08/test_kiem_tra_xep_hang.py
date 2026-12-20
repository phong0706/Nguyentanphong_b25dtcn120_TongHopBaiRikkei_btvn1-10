import random
from kiem_tra_xep_hang import check_ranking


def test_bang_dung():
    data = [("05:30", 250, "FT101"), ("09:15", 250, "FT103"), ("10:00", 275, "FT110"), ("06:30", 290, "FT108")]
    assert check_ranking(data) == "Đúng thứ tự"


def test_cung_gia_sai_gio():
    data = [("09:15", 250, "FT103"), ("05:30", 250, "FT101")]
    assert check_ranking(data) == "Sai ở vị trí 1: FT103 đứng trước FT101"


def test_sai_gia_o_giua():
    data = [("05:30", 250, "FT101"), ("06:30", 290, "FT108"), ("10:00", 275, "FT110")]
    assert check_ranking(data) == "Sai ở vị trí 2: FT108 đứng trước FT110"


def test_rong_mot_chuyen_va_trung_hoan_toan():
    assert check_ranking([]) == "Đúng thứ tự"
    assert check_ranking([("07:00", 310, "FT102")]) == "Đúng thứ tự"
    assert check_ranking([("07:00", 310, "FT102"), ("07:00", 310, "FT112")]) == "Đúng thứ tự"


def test_doi_chieu_voi_sorted():
    rng = random.Random(17)
    for _ in range(300):
        data = [("%02d:00" % rng.randint(5, 8), rng.choice((250, 275)), "FT%03d" % k) for k in range(rng.randint(0, 6))]
        ok = data == sorted(data, key=lambda t: (t[1], t[0]))
        assert (check_ranking(data) == "Đúng thứ tự") == ok
