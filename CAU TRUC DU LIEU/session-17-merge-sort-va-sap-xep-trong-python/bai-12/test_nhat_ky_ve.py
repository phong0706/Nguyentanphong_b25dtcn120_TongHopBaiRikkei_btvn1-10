import random
import time
from nhat_ky_ve import merge_logs, report, valid_tickets

A = [("07:00:05", "G01", "bán", "V101"), ("07:00:09", "G02", "bán", "V102"),
     ("07:02:00", "G04", "hủy", "V101"), ("07:05:30", "G06", "hủy", "V109")]
B = [("07:00:05", "G01", "bán", "V101"), ("07:00:09", "G03", "bán", "V103"),
     ("07:02:00", "G04", "hủy", "V101"), ("07:03:10", "G05", "bán", "V102"), ("07:07:00", "G07", "đổi", "V103")]


def test_tron_bo_trung_cung_thoi_diem_a_truoc():
    merged, dropped = merge_logs(A, B)
    assert [r[1] for r in merged] == ["G01", "G02", "G03", "G04", "G05", "G06", "G07"] and dropped == 2


def test_ve_hieu_luc_va_canh_bao():
    merged, _ = merge_logs(A, B)
    active, warnings = valid_tickets(merged)
    assert active == ["V102", "V103"]
    assert warnings == ["07:03:10 G05: vé V102 đã bán", "07:05:30 G06: hủy vé V109 chưa bán", "07:07:00 G07: loại giao dịch lạ đổi"]


def test_bao_cao_va_rong():
    assert report(A, B)[0] == "Giao dịch: 7 | Bỏ trùng: 2 | Vé còn hiệu lực: 2"
    assert report([], []) == ["Giao dịch: 0 | Bỏ trùng: 0 | Vé còn hiệu lực: 0"]
    assert merge_logs([], B[:2])[0] == B[:2]


def test_khong_sua_dau_vao():
    a, b = list(A), list(B)
    report(a, b)
    assert a == A and b == B


def test_100000_ban_ghi():
    rng = random.Random(17)
    times = sorted(rng.sample(range(86400), 60000))
    rows = [("%05d" % t, "G%06d" % k, "bán", "V%06d" % k) for k, t in enumerate(times)]
    a = [r for r in rows if rng.random() < 0.8]
    b = [r for r in rows if rng.random() < 0.8]
    start = time.perf_counter()
    merged, dropped = merge_logs(a, b)
    assert time.perf_counter() - start < 2, "quá chậm"
    assert len(merged) + dropped == len(a) + len(b)
    assert [r[0] for r in merged] == sorted(r[0] for r in merged)
