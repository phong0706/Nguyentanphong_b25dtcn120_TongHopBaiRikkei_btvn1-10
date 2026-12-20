import random
import time
from xep_theo_lo import merge_batches, sort_tickets, split_batches

T = [("V01", 290), ("V02", 250), ("V03", 310), ("V04", 250), ("V05", 275),
     ("V06", 330), ("V07", 265), ("V08", 250), ("V09", 290)]


def test_chia_lo():
    assert split_batches(T[:5], 2) == [[("V02", 250), ("V01", 290)], [("V04", 250), ("V03", 310)], [("V05", 275)]]
    assert split_batches([], 3) == []


def test_kich_ban_lo_2():
    ranked, line = sort_tickets(T, 2)
    assert [c for c, _ in ranked] == ["V02", "V04", "V08", "V07", "V05", "V01", "V09", "V03", "V06"]
    assert line == "Số lô: 5 | Lần trộn: 4 | Vòng trộn: 3"


def test_lo_lon_lo_1_va_loi():
    assert sort_tickets(T, 100)[1] == "Số lô: 1 | Lần trộn: 0 | Vòng trộn: 0"
    assert sort_tickets(T, 1)[1] == "Số lô: 9 | Lần trộn: 8 | Vòng trộn: 4"
    assert sort_tickets([], 4) == ([], "Số lô: 0 | Lần trộn: 0 | Vòng trộn: 0")
    for bad in (0, -3, 2.5):
        assert sort_tickets(T, bad) == "Kích thước lô phải là số nguyên dương"


def test_on_dinh_va_khong_sua():
    rng = random.Random(17)
    for _ in range(100):
        data = [("V%03d" % k, rng.choice((250, 275, 290))) for k in range(rng.randint(0, 30))]
        copy = list(data)
        ranked, _ = sort_tickets(data, rng.randint(1, 7))
        assert ranked == sorted(copy, key=lambda t: t[1]) and data == copy
    assert merge_batches([]) == ([], 0, 0)


def test_200000_ve_lo_5000():
    rng = random.Random(9)
    data = [("V%06d" % k, rng.randint(150, 450)) for k in range(200000)]
    start = time.perf_counter()
    ranked, line = sort_tickets(data, 5000)
    assert time.perf_counter() - start < 4, "quá chậm"
    assert line == "Số lô: 40 | Lần trộn: 39 | Vòng trộn: 6"
    assert ranked == sorted(data, key=lambda t: t[1])
