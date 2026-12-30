import threading as _threading

_threading.stack_size(64 * 1024 * 1024)


def run_limited(task, seconds, message):
    """Chạy task tối đa seconds giây; quá giờ thì test thất bại với lời nhắn message."""
    box, errors = [], []

    def target():
        try:
            box.append(task())
        except BaseException as error:
            errors.append(error)

    worker = _threading.Thread(target=target, daemon=True)
    worker.start()
    worker.join(seconds)
    if errors:
        raise errors[0]
    assert box, message
    return box[0]


import random
from ghep_phong_doan import sort_rooms, find_pair, pair_rooms, pair_many

ROOMS = [("P101", 700), ("P102", 450), ("P203", 950), ("P204", 610), ("P305", 520), ("P306", 890), ("P407", 780)]


def test_kich_ban_cua_de():
    assert pair_many(ROOMS, [1310, 1400, 1040, 2000]) == [
        "Ngân sách 1310: P204 (610) + P101 (700), 6 bước", "Ngân sách 1400: P102 (450) + P203 (950), 1 bước",
        "Ngân sách 1040: không ghép được, 6 bước", "Ngân sách 2000: không ghép được, 6 bước"]
    assert pair_rooms(ROOMS, 1310) == "Ngân sách 1310: P204 (610) + P101 (700), 6 bước"


def test_xep_khong_doi_list_goc():
    rooms = [("P101", 700), ("P102", 450), ("P203", 950), ("P204", 610), ("P305", 520), ("P306", 890), ("P407", 780)]
    assert sort_rooms(rooms) == [("P102", 450), ("P305", 520), ("P204", 610), ("P101", 700), ("P407", 780), ("P306", 890), ("P203", 950)]
    pair_rooms(rooms, 1310)
    pair_many(rooms, [1310, 1400])
    assert rooms[0] == ("P101", 700) and rooms[-1] == ("P407", 780), "không được đổi thứ tự list rooms của khách sạn"
    assert sort_rooms([("B", 500), ("A", 500)]) == [("A", 500), ("B", 500)]


def test_rong_mot_phong_va_cung_gia():
    assert pair_rooms([], 1400) == "Ngân sách 1400: không ghép được, 0 bước"
    assert pair_rooms([("P501", 700)], 1400) == "Ngân sách 1400: không ghép được, 0 bước"
    assert pair_rooms([("P502", 700), ("P501", 700)], 1400) == "Ngân sách 1400: P501 (700) + P502 (700), 1 bước"


def test_doi_chieu_vet_can_tren_300_bo_nho():
    rng = random.Random(21)
    for _ in range(300):
        rooms = [("P%d" % k, rng.randint(4, 12) * 50) for k in range(rng.randint(0, 8))]
        budget = rng.randint(8, 24) * 50
        co = any(rooms[i][1] + rooms[j][1] == budget for i in range(len(rooms)) for j in range(i + 1, len(rooms)))
        ordered = sort_rooms(rooms)
        pair, steps = find_pair(ordered, budget)
        assert steps <= max(0, len(rooms) - 1)
        if pair is None:
            assert not co
        else:
            assert pair[0] < pair[1] and ordered[pair[0]][1] + ordered[pair[1]][1] == budget


def test_pair_many_chi_xep_mot_lan():
    import ghep_phong_doan as module
    calls = []
    original = module.sort_rooms

    def counting(rooms):
        calls.append(1)
        return original(rooms)

    module.sort_rooms = counting
    try:
        module.pair_many(list(ROOMS), [1310, 1400, 1040, 2000, 800])
    finally:
        module.sort_rooms = original
    assert len(calls) == 1, f"pair_many gọi sort_rooms {len(calls)} lần, cần đúng 1 lần"


def test_20000_phong_100_ngan_sach_trong_2_giay():
    rng = random.Random(21)
    prices = rng.sample(range(300, 900000), 20000)
    rooms = [("P%05d" % k, prices[k]) for k in range(20000)]
    lines = run_limited(lambda: pair_many(rooms, [10 ** 9] * 99 + [prices[0] + prices[1]]), 2, "quá 2 giây: mỗi ngân sách chỉ được duyệt danh sách một lượt")
    assert len(lines) == 100 and lines[0].endswith("không ghép được, 19999 bước") and "không ghép được" not in lines[-1]
