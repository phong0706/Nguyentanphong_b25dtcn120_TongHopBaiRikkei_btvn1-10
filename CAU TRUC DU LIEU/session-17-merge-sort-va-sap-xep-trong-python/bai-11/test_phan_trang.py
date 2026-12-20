import random
import time
from phan_trang import get_page, page_count

TRIPS = [("FT105", "13:00", 290, 5), ("FT101", "05:30", 250, 12), ("FT108", "06:30", 290, 12),
         ("FT103", "09:15", 250, 0), ("FT102", "07:00", 310, 20), ("FT110", "10:00", 275, 12),
         ("FT112", "22:00", 250, 8)]


def codes(lines):
    return [line.split()[1] for line in lines]


def test_so_trang():
    assert [page_count(t, 3) for t in (0, 1, 3, 4, 7)] == [0, 1, 1, 2, 3]


def test_ba_trang_gia_tang():
    assert codes(get_page(TRIPS, "giá tăng", 1, 3)) == ["FT101", "FT103", "FT112"]
    assert codes(get_page(TRIPS, "giá tăng", 2, 3)) == ["FT110", "FT105", "FT108"]
    assert get_page(TRIPS, "giá tăng", 3, 3) == ["7. FT102 07:00 310 nghìn, 20 ghế"]


def test_nhieu_ghe_trong_on_dinh():
    assert codes(get_page(TRIPS, " Nhiều ghế trống ", 1, 4)) == ["FT102", "FT101", "FT108", "FT110"]


def test_thong_bao_theo_thu_tu_kiem_tra():
    assert get_page(TRIPS, "giá tăng", 4, 3) == ["Trang 4 không tồn tại (có 3 trang)"]
    assert get_page(TRIPS, "giá tăng", 0, 3) == ["Trang 0 không tồn tại (có 3 trang)"]
    assert get_page(TRIPS, "rẻ", 9, 0) == ["Kích thước trang phải từ 1 đến 50"]
    assert get_page([], "rẻ", 1, 5) == ["Tiêu chí không hợp lệ: rẻ"]
    assert get_page([], "giờ sớm", 2, 51) == ["Kích thước trang phải từ 1 đến 50"]
    assert get_page([], "giờ sớm", 2, 5) == ["Không có chuyến"]


def test_ghep_moi_trang_du_moi_chuyen_va_khong_sua_dau_vao():
    rng = random.Random(17)
    data = [("FT%03d" % k, "%02d:00" % rng.randint(5, 22), rng.choice((250, 275, 290)), rng.randint(0, 9)) for k in range(41)]
    copy = list(data)
    seen = []
    for page in range(1, page_count(41, 6) + 1):
        seen += codes(get_page(data, "giá tăng", page, 6))
    assert seen == [t[0] for t in sorted(copy, key=lambda t: t[2])] and data == copy


def test_10000_chuyen_100_trang():
    rng = random.Random(7)
    data = [("FT%05d" % k, "%02d:%02d" % (rng.randint(0, 23), rng.randint(0, 59)), rng.randint(150, 450), rng.randint(0, 40)) for k in range(10000)]
    start = time.perf_counter()
    for page in range(1, 101):
        get_page(data, "giờ sớm", page, 50)
    assert time.perf_counter() - start < 3, "quá chậm"
