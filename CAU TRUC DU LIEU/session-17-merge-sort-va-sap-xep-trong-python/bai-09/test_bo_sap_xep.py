import random
import time
from bo_sap_xep import merge_sort_by, sort_trips, summary

TRIPS = [("FT105", "13:00", 290, 4.6), ("FT101", "05:30", 250, 4.8), ("FT108", "06:30", 290, 4.9),
         ("FT103", "09:15", 250, 4.6), ("FT102", "07:00", 310, 4.8), ("FT110", "10:00", 275, 4.6)]


def test_ba_tieu_chi():
    assert summary(TRIPS, "giá tăng") == "giá tăng: FT101, FT103, FT110, FT105, FT108, FT102"
    assert summary(TRIPS, "giờ sớm") == "giờ sớm: FT101, FT108, FT102, FT103, FT110, FT105"
    assert summary(TRIPS, "đánh giá cao") == "đánh giá cao: FT108, FT101, FT102, FT105, FT103, FT110"


def test_tieu_chi_khac_kieu_va_sai():
    assert summary(TRIPS, "  GIÁ TĂNG ") == summary(TRIPS, "giá tăng")
    assert summary(TRIPS, "mới nhất") == "Tiêu chí không hợp lệ: mới nhất"
    assert sort_trips(TRIPS, " Rẻ ") == "Tiêu chí không hợp lệ: rẻ"


def test_on_dinh_va_khong_sua_dau_vao():
    trips = list(TRIPS)
    ranked = sort_trips(trips, "giá tăng")
    assert trips == TRIPS and ranked is not trips
    data = [(k, k % 3) for k in range(30)]
    assert merge_sort_by(data, lambda p: p[1]) == sorted(data, key=lambda p: p[1])


def test_rong_va_mot_chuyen():
    assert summary([], "giờ sớm") == "Không có chuyến"
    assert sort_trips([TRIPS[0]], "đánh giá cao") == [TRIPS[0]]


def test_20000_chuyen_trong_2_giay():
    rng = random.Random(17)
    trips = [("FT%05d" % k, "%02d:%02d" % (rng.randint(0, 23), rng.randint(0, 59)), rng.randint(150, 450), rng.randint(30, 50) / 10)
             for k in range(20000)]
    start = time.perf_counter()
    ranked = sort_trips(trips, "giá tăng")
    assert time.perf_counter() - start < 2, "quá chậm"
    assert ranked == sorted(trips, key=lambda t: t[2])
