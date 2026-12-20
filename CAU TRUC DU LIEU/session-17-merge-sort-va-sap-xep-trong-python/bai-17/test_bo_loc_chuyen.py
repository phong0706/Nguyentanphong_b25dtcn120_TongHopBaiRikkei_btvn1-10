import random
import time
from bo_loc_chuyen import check_criteria, sort_trips

T = [{"code": "FT105", "time": "13:00", "price": 290, "rating": 4.6, "seats": 5},
     {"code": "FT101", "time": "05:30", "price": 250, "rating": 4.8, "seats": 12},
     {"code": "FT108", "time": "06:30", "price": 290, "rating": 4.9, "seats": 12},
     {"code": "FT103", "time": "09:15", "price": 250, "rating": 4.6, "seats": 0},
     {"code": "FT102", "time": "07:00", "price": 310, "rating": 4.8, "seats": 20},
     {"code": "FT110", "time": "10:00", "price": 250, "rating": 4.8, "seats": 12}]


def test_gia_tang_gio_muon():
    assert sort_trips(T, ["giá tăng", "giờ muộn"]) == (["FT110", "FT103", "FT101", "FT105", "FT108", "FT102"], [])


def test_danh_gia_cao_roi_gia_tang():
    assert sort_trips(T, ["đánh giá cao", "giá tăng"])[0] == ["FT108", "FT101", "FT110", "FT102", "FT103", "FT105"]


def test_bang_nhau_theo_ma_va_khong_tieu_chi():
    assert sort_trips(T, ["nhiều ghế trống"])[0] == ["FT102", "FT101", "FT108", "FT110", "FT105", "FT103"]
    assert sort_trips(T, [])[0] == ["FT101", "FT102", "FT103", "FT105", "FT108", "FT110"]


def test_tieu_chi_lap_sai_mau_thuan():
    assert check_criteria([" GIÁ TĂNG", "giá tăng", "giờ sớm"]) == ["giá tăng", "giờ sớm"]
    assert check_criteria(["giá tăng", "mới nhất"]) == "Tiêu chí không hợp lệ: mới nhất"
    assert sort_trips(T, ["giờ sớm", "giờ muộn"]) == "Tiêu chí mâu thuẫn: giờ muộn"


def test_thieu_truong_va_khong_sua():
    data = list(T) + [{"code": "FT112", "time": "22:00", "price": 275}, {"time": "08:00", "price": 1, "rating": 1, "seats": 1}]
    copy = list(data)
    codes, skipped = sort_trips(data, ["giá tăng"])
    assert len(codes) == 6 and skipped == ["Bỏ qua FT112: thiếu trường rating", "Bỏ qua ?: thiếu trường code"]
    assert data == copy


def test_20000_chuyen_ba_tieu_chi():
    rng = random.Random(17)
    data = [{"code": "F%05d" % k, "time": "%02d:%02d" % (rng.randint(0, 23), rng.choice((0, 30))), "price": rng.choice((250, 275, 290)),
             "rating": rng.choice((4.6, 4.8)), "seats": rng.randint(0, 3)} for k in range(20000)]
    start = time.perf_counter()
    codes, _ = sort_trips(data, ["đánh giá cao", "giờ muộn", "giá tăng"])
    assert time.perf_counter() - start < 2, "quá chậm"
    key = {t["code"]: t for t in data}
    for a, b in zip(codes, codes[1:]):
        x, y = key[a], key[b]
        assert (-x["rating"], y["time"], x["price"], a) <= (-y["rating"], x["time"], y["price"], b)
