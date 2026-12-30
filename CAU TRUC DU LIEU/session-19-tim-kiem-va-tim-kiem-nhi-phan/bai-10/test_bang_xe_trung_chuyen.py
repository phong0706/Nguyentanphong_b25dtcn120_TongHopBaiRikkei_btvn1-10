import random
import time
from bang_xe_trung_chuyen import next_departures, board_line, departures_between

TIMES = ["05:30", "06:15", "07:00", "07:00", "08:45", "10:30", "13:00", "16:20", "21:00"]


def test_kich_ban_cua_de():
    assert [board_line(TIMES, t) for t in ["06:50", "07:00", "21:00", "21:01"]] == [
        "Chuyến kế tiếp: 07:00", "Chuyến kế tiếp: 07:00", "Chuyến kế tiếp: 21:00", "Hết chuyến hôm nay"]
    assert next_departures(TIMES, "07:00", 3) == ["07:00", "07:00", "08:45"]
    assert departures_between(TIMES, "07:00", "13:00") == ["07:00", "07:00", "08:45", "10:30", "13:00"]


def test_gio_va_khung_sai():
    assert board_line(TIMES, "7:00") == "Giờ không hợp lệ: 7:00"
    assert next_departures(TIMES, "24:00", 2) == "Giờ không hợp lệ: 24:00"
    assert departures_between(TIMES, "13:00", "07:00") == "Khung giờ không hợp lệ: 13:00 - 07:00"
    assert departures_between(TIMES, "07:00", "12:60") == "Giờ không hợp lệ: 12:60"


def test_k_va_cuoi_ngay():
    assert next_departures(TIMES, "20:00", 3) == ["21:00"]
    assert next_departures(TIMES, "05:00", 0) == []
    assert next_departures(TIMES, "05:00", -2) == []
    assert next_departures(TIMES, "00:00", 2) == ["05:30", "06:15"]


def test_rong_va_khung_mot_diem():
    assert board_line([], "06:00") == "Hết chuyến hôm nay"
    assert departures_between(TIMES, "07:00", "07:00") == ["07:00", "07:00"]
    assert departures_between(TIMES, "07:01", "08:44") == []


def test_khong_sua_dau_vao_va_du_lieu_lon():
    times = list(TIMES)
    next_departures(times, "07:00", 2)
    departures_between(times, "06:00", "09:00")
    assert times == TIMES
    rng = random.Random(19)
    big = sorted("%02d:%02d" % (rng.randint(0, 23), rng.randint(0, 59)) for _ in range(50000))
    queries = ["%02d:%02d" % (rng.randint(0, 23), rng.randint(0, 59)) for _ in range(10000)]
    start = time.perf_counter()
    for q in queries:
        board_line(big, q)
    assert time.perf_counter() - start < 2, "quá chậm"
    q = queries[0]
    assert board_line(big, q) == ("Chuyến kế tiếp: " + min(t for t in big if t >= q) if any(t >= q for t in big) else "Hết chuyến hôm nay")
