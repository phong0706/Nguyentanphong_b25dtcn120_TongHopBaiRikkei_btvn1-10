import random
from dem_don_khung_gio import load_times, count_in_window

A = ["07:05", "07:40", "08:00", "09:15", "10:00"]
B = ["07:30", "08:00", "08:45", "10:00", "11:20"]


def test_kich_ban_cua_de():
    times = load_times(A, B)
    assert times == ["07:05", "07:30", "07:40", "08:00", "08:00", "08:45", "09:15", "10:00", "10:00", "11:20"]
    assert [count_in_window(times, s, e) for s, e in [("07:00", "08:00"), ("08:00", "10:00"), ("10:00", "12:00")]] == [3, 4, 3]


def test_khung_lien_nhau_khong_dem_trung():
    times = load_times(A, B)
    assert count_in_window(times, "07:00", "09:00") + count_in_window(times, "09:00", "12:00") == len(times)


def test_khung_rong_va_sai():
    times = load_times(A, B)
    assert count_in_window(times, "08:00", "08:00") == 0
    assert count_in_window(times, "10:00", "08:00") == "Khung giờ không hợp lệ: 10:00 - 08:00"
    assert count_in_window([], "07:00", "12:00") == 0


def test_khong_sua_dau_vao():
    a, b = list(A), list(B)
    load_times(a, b)
    assert a == A and b == B


def test_ngau_nhien_so_voi_dem_tung_don():
    rng = random.Random(19)
    for _ in range(200):
        a = sorted("%02d:%02d" % (rng.randint(6, 12), rng.choice((0, 15, 30, 45))) for _ in range(rng.randint(0, 15)))
        b = sorted("%02d:%02d" % (rng.randint(6, 12), rng.choice((0, 15, 30, 45))) for _ in range(rng.randint(0, 15)))
        times = load_times(a, b)
        s, e = sorted("%02d:%02d" % (rng.randint(6, 12), rng.choice((0, 15, 30, 45))) for _ in range(2))
        assert count_in_window(times, s, e) == sum(1 for t in a + b if s <= t < e)
