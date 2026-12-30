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
from doi_soat_hai_so import match_brute, match_two_pointers, match_hash, match_line

ROOMS = [300, 450, 450, 700, 900, 1200]
EXTRAS = [50, 120, 200, 380, 500]


def test_kich_ban_cua_de():
    assert match_line(ROOMS, EXTRAS, 1080) == "Hóa đơn 1080: tiền phòng 700 + phụ thu 380, 5 bước"
    assert match_line(ROOMS, EXTRAS, 500) == "Hóa đơn 500: tiền phòng 300 + phụ thu 200, 3 bước"
    assert match_line(ROOMS, EXTRAS, 2000) == "Hóa đơn 2000: không khớp, 6 bước"
    assert match_line(ROOMS, EXTRAS, 100) == "Hóa đơn 100: không khớp, 5 bước"


def test_mot_so_rong_va_do_dai_khac_nhau():
    assert match_two_pointers([], EXTRAS, 500) == (None, 0)
    assert match_two_pointers(ROOMS, [], 500) == (None, 0)
    assert match_hash([], EXTRAS, 500) is None and match_brute(ROOMS, [], 500) is None
    assert match_two_pointers([100], [1, 2, 3, 4, 5, 6, 7, 8, 9], 105) == ((0, 4), 5)


def test_cung_gia_tri_o_hai_so_la_hop_le():
    assert match_two_pointers([400], [400], 800) == ((0, 0), 1)
    assert match_hash([400], [400], 800) == (0, 0)
    assert match_two_pointers([400, 400], [100], 800) == (None, 2), "hai khoản cùng sổ không được ghép với nhau"


def test_so_buoc_khong_qua_tong_do_dai():
    for invoice in range(300, 1800, 10):
        pair, steps = match_two_pointers(ROOMS, EXTRAS, invoice)
        assert steps <= len(ROOMS) + len(EXTRAS)


def test_ba_ham_cung_ket_luan_tren_500_bo_nho():
    rng = random.Random(21)
    for _ in range(500):
        a = sorted(rng.randint(1, 15) * 50 for _ in range(rng.randint(0, 7)))
        b = sorted(rng.randint(1, 15) * 10 for _ in range(rng.randint(0, 7)))
        x = rng.randint(6, 90) * 10
        r1, (r2, steps), r3 = match_brute(a, b, x), match_two_pointers(a, b, x), match_hash(a, b, x)
        assert (r1 is None) == (r2 is None) == (r3 is None), (a, b, x)
        for r in (r2, r3):
            if r is not None:
                assert 0 <= r[0] < len(a) and 0 <= r[1] < len(b) and a[r[0]] + b[r[1]] == x


def test_ham_bang_bam_khong_can_so_da_xep():
    assert match_hash([900, 300, 700], [500, 50, 380], 1080) == (2, 2)
    assert match_hash([900, 300, 700], [200, 50, 200], 500) == (1, 0)


def test_200000_khoan_moi_so_trong_2_giay():
    a = list(range(0, 400000, 2))
    b = list(range(1, 400001, 2))
    assert run_limited(lambda: match_two_pointers(a, b, 10), 2, "quá 2 giây") == (None, 200005)
    assert run_limited(lambda: match_hash(a, b, 10), 2, "quá 2 giây: mỗi sổ chỉ được duyệt một lượt") is None
    assert run_limited(lambda: match_two_pointers(a, b, 399999 + 399998), 2, "quá 2 giây")[0] == (199999, 199999)
