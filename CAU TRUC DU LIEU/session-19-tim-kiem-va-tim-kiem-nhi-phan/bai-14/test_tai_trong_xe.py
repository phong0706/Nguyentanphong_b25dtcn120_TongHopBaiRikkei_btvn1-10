import random
import time
from tai_trong_xe import trips_needed, min_capacity, plan

W = [12, 7, 30, 8, 15, 22, 5, 9]


def brute(weights, d):
    c = max(weights)
    while trips_needed(weights, c) > d:
        c += 1
    return c


def test_kich_ban_cua_de():
    assert min_capacity(W, 3) == (49, 7)
    assert min_capacity(W, 1)[0] == 108
    assert min_capacity(W, 8)[0] == 30 and min_capacity(W, 10)[0] == 30
    assert plan(W, 49) == [[12, 7, 30], [8, 15, 22], [5, 9]]
    assert len(plan(W, 48)) == 4


def test_du_lieu_sai():
    assert min_capacity([], 3) == "Không có kiện"
    assert min_capacity(W, 0) == "Số chuyến không hợp lệ: 0"
    assert min_capacity([5, 0, 7], 2) == "Khối lượng không hợp lệ: 0"
    assert min_capacity([5, -2], 2) == "Khối lượng không hợp lệ: -2"


def test_dung_la_nho_nhat():
    for d in range(1, 9):
        c, _ = min_capacity(W, d)
        assert trips_needed(W, c) <= d and (c == max(W) or trips_needed(W, c - 1) > d)


def test_ngau_nhien_so_voi_vet_can_va_so_lan_kiem():
    rng = random.Random(19)
    for _ in range(100):
        w = [rng.randint(1, 30) for _ in range(rng.randint(1, 12))]
        d = rng.randint(1, 13)
        c, checks = min_capacity(w, d)
        assert c == brute(w, d)
        assert checks <= sum(w).bit_length() + 1


def test_100000_kien_trong_2_giay():
    rng = random.Random(19)
    w = [rng.randint(1, 500) for _ in range(100000)]
    start = time.perf_counter()
    c, checks = min_capacity(w, 250)
    assert time.perf_counter() - start < 2, "quá chậm (có thử từng tải trọng không?)"
    assert trips_needed(w, c) <= 250 < trips_needed(w, c - 1)
