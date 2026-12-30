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
from canh_bao_cao_diem import window_sums, hot_windows, merge_alerts, alert_report

COUNTS = [5, 3, 2, 1, 1, 4, 12, 30, 48, 70, 85, 76, 60, 41, 38, 35, 44, 52, 58, 72, 90, 66, 31, 12]


def brute_sums(counts, k):
    if k <= 0 or k > len(counts):
        return []
    return [sum(counts[s:s + k]) for s in range(len(counts) - k + 1)]


def test_kich_ban_cua_de():
    assert window_sums(COUNTS, 3) == brute_sums(COUNTS, 3) and len(window_sums(COUNTS, 3)) == 22
    assert hot_windows(COUNTS, 3, 200) == [8, 9, 10, 18, 19]
    assert alert_report(COUNTS, 3, 200) == "Cao điểm (3 giờ, ngưỡng 200): 8h-12h, 18h-21h"
    assert alert_report(COUNTS, 3, 500) == "Cao điểm (3 giờ, ngưỡng 500): không có"


def test_cua_so_khong_hop_le():
    assert window_sums(COUNTS, 0) == [] and window_sums(COUNTS, -2) == [] and window_sums(COUNTS, 25) == [] and window_sums([], 1) == []
    assert hot_windows(COUNTS, 25, 1) == []
    assert alert_report(COUNTS, 25, 10) == "Cửa sổ 25 giờ không hợp lệ" and alert_report(COUNTS, 0, 10) == "Cửa sổ 0 giờ không hợp lệ"


def test_cua_so_bang_ca_ngay_va_nguong_bang_dung_tong():
    assert window_sums(COUNTS, 24) == [sum(COUNTS)]
    assert alert_report(COUNTS, 24, sum(COUNTS)) == f"Cao điểm (24 giờ, ngưỡng {sum(COUNTS)}): 0h-23h"
    assert hot_windows([10, 20, 30], 2, 30) == [0, 1], "tổng bằng đúng ngưỡng vẫn là cao điểm"


def test_gop_chong_len_va_noi_lien():
    assert merge_alerts([0, 3, 7], 3) == [(0, 5), (7, 9)], "0-2 và 3-5 nối liền nhau nên gộp thành 0-5"
    assert merge_alerts([0, 4], 3) == [(0, 2), (4, 6)], "0-2 và 4-6 cách nhau giờ 3 nên không gộp"
    assert merge_alerts([2, 3, 4, 5], 2) == [(2, 6)] and merge_alerts([], 3) == [] and merge_alerts([5], 1) == [(5, 5)]


def test_moi_gio_deu_cao_diem_va_khong_doi_list():
    counts = [100] * 6
    assert alert_report(counts, 2, 200) == "Cao điểm (2 giờ, ngưỡng 200): 0h-5h"
    assert counts == [100] * 6


def test_khop_cong_truc_tiep_tren_300_bo_ngau_nhien():
    rng = random.Random(21)
    for _ in range(300):
        counts = [rng.randint(0, 50) for _ in range(rng.randint(0, 15))]
        k = rng.randint(-1, 17)
        threshold = rng.randint(0, 120)
        sums = brute_sums(counts, k)
        assert window_sums(counts, k) == sums, (counts, k)
        starts = [s for s in range(len(sums)) if sums[s] >= threshold]
        assert hot_windows(counts, k, threshold) == starts
        covered = set()
        for s in starts:
            covered.update(range(s, s + k))
        got = set()
        alerts = merge_alerts(starts, k)
        for first, last in alerts:
            got.update(range(first, last + 1))
        assert got == covered, (counts, k, threshold)
        for a, b in zip(alerts, alerts[1:]):
            assert a[1] + 1 < b[0], "hai khoảng liền nhau phải được gộp"


def test_300000_gio_cua_so_50000_trong_2_giay():
    counts = [(k * 37) % 101 for k in range(300000)]
    sums = run_limited(lambda: window_sums(counts, 50000), 2, "quá 2 giây: không được cộng lại từng cửa sổ")
    assert len(sums) == 250001 and sums[0] == sum(counts[:50000]) and sums[-1] == sum(counts[-50000:])
    assert run_limited(lambda: alert_report(counts, 50000, 0), 2, "quá 2 giây") == "Cao điểm (50000 giờ, ngưỡng 0): 0h-299999h"
