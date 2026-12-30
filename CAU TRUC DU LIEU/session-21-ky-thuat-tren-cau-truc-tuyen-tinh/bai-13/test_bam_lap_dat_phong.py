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
from bam_lap_dat_phong import first_repeat_brute, first_repeat, repeats_within, clean, repeat_line

RECORDS = [("KH07", "P204", "12/03"), ("KH11", "P101", "12/03"), ("KH07", "P204", "12/03"), ("KH20", "P305", "13/03"),
           (" kh11", "p101 ", "12/03"), ("KH07", "P204", "14/03"), ("KH20", "P305", "13/03"), ("KH07", "P204", "12/03"),
           ("KH07", "P204", "12/03")]


def test_kich_ban_cua_de():
    assert repeat_line(RECORDS, 2) == "k = 2: 2 lượt bấm lặp ở dòng 3, 9; giữ 7/9 bản ghi"
    assert repeat_line(RECORDS, 3) == "k = 3: 4 lượt bấm lặp ở dòng 3, 5, 7, 9; giữ 5/9 bản ghi"
    assert repeat_line(RECORDS, 5) == "k = 5: 5 lượt bấm lặp ở dòng 3, 5, 7, 8, 9; giữ 4/9 bản ghi"
    assert repeat_line(RECORDS, 0) == "k = 0: không có lượt bấm lặp; giữ 9/9 bản ghi"
    assert first_repeat(RECORDS, 2) == (0, 2) and first_repeat(RECORDS, 1) == (7, 8) and first_repeat(RECORDS, 0) is None


def test_so_voi_vi_tri_gan_nhat_khong_phai_vi_tri_dau():
    a = [("K", "P", "1")] + [("X%d" % k, "P", "1") for k in range(4)] + [("K", "P", "1"), ("Y", "P", "1"), ("K", "P", "1")]
    assert repeats_within(a, 3) == [7], "bản ghi 7 cách bản ghi cùng khóa gần nhất (vị trí 5) 2 vị trí"
    assert first_repeat(a, 3) == (5, 7) and first_repeat_brute(a, 3) == (5, 7)
    assert repeats_within([("K", "P", "1")] * 4, 1) == [1, 2, 3]


def test_khac_ngay_la_dat_that_va_khoa_viet_khac_kieu():
    assert repeats_within([("KH07", "P204", "12/03"), ("KH07", "P204", "14/03")], 5) == []
    assert repeats_within([("KH07", "P204", "12/03"), ("kh07 ", " p204", "12/03")], 1) == [1]


def test_rong_k_bang_0_va_k_am():
    assert repeats_within([], 3) == [] and first_repeat([], 3) is None and clean([], 3) == []
    assert repeats_within([("K", "P", "1")] * 3, 0) == []
    for func in (repeats_within, first_repeat, first_repeat_brute):
        try:
            func(RECORDS, -1)
        except ValueError as error:
            assert str(error) == "k không được âm"
        else:
            assert False, "k âm phải báo ValueError"


def test_clean_giu_thu_tu_va_khong_doi_list_goc():
    goc = list(RECORDS)
    kept = clean(RECORDS, 3)
    assert RECORDS == goc and len(kept) == 5
    assert kept == [RECORDS[0], RECORDS[1], RECORDS[3], RECORDS[5], RECORDS[7]]


def test_doi_chieu_vet_can_tren_400_bo_nho():
    rng = random.Random(21)
    for _ in range(400):
        a = [(rng.choice("ABC"), rng.choice("PQ"), "1") for _ in range(rng.randint(0, 12))]
        k = rng.randint(0, 6)
        assert first_repeat(a, k) == first_repeat_brute(a, k), (a, k)
        reps = repeats_within(a, k)
        assert (reps[0] if reps else None) == (first_repeat_brute(a, k)[1] if first_repeat_brute(a, k) else None)


def test_200000_ban_ghi_trong_2_giay():
    a = [("KH%d" % (j % 150000), "P1", "1") for j in range(200000)]
    result = run_limited(lambda: repeats_within(a, 100000), 2, "quá 2 giây: mỗi bản ghi chỉ được tra từ điển một lần, không dò lại k bản ghi phía trước")
    assert result == []
    assert run_limited(lambda: len(repeats_within(a, 150000)), 2, "quá 2 giây") == 50000
