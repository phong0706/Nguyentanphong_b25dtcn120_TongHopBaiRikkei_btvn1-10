import random
import time
from xep_hang_danh_gia import summary, rank_products


def test_tong_sao():
    assert summary([0, 0, 1, 3, 9]) == (60, 13)
    assert summary([0, 0, 0, 0, 0]) == (0, 0)


def test_xep_theo_trung_binh():
    lines = rank_products([("A", [0, 0, 0, 0, 1]), ("B", [1, 0, 0, 0, 0]), ("C", [0, 0, 1, 0, 0])])
    assert lines == ["1. A | 5.00 sao | 1 đánh giá", "2. C | 3.00 sao | 1 đánh giá", "3. B | 1.00 sao | 1 đánh giá"]


def test_cung_diem_nhieu_danh_gia_truoc_roi_ma():
    lines = rank_products([("SP202", [0, 0, 0, 1, 1]), ("SP204", [0, 0, 0, 2, 2]), ("SP200", [0, 0, 0, 1, 1])])
    assert lines == ["1. SP204 | 4.50 sao | 4 đánh giá", "2. SP200 | 4.50 sao | 2 đánh giá",
                     "3. SP202 | 4.50 sao | 2 đánh giá"]


def test_so_chinh_xac_khong_so_so_lam_tron():
    lines = rank_products([("X", [0, 0, 0, 1, 2]), ("Y", [0, 0, 0, 33, 67])])
    assert lines[0].startswith("1. Y | 4.67") and lines[1].startswith("2. X | 4.67")


def test_chua_co_va_khong_hop_le():
    lines = rank_products([("P9", [0, 0, 0, 0, 0]), ("P2", [0, 0, 0, 0, 0]), ("P5", [1, 2, -1, 0, 3]),
                           ("P6", [1, 2, 3]), ("P1", [0, 0, 0, 0, 3])])
    assert lines == ["1. P1 | 5.00 sao | 3 đánh giá", "- P2 | chưa có đánh giá", "- P9 | chưa có đánh giá",
                     "Bỏ qua P5: số đánh giá không hợp lệ", "Bỏ qua P6: số đánh giá không hợp lệ"]
    assert rank_products([]) == []


def test_1500_san_pham():
    rng = random.Random(11)
    products = [("SP%04d" % k, [rng.randint(0, 9) for _ in range(5)]) for k in range(1500)]
    start = time.perf_counter()
    lines = rank_products(products)
    assert time.perf_counter() - start < 3, "quá chậm"
    def key(p):
        s = sum((i + 1) * c for i, c in enumerate(p[1])); t = sum(p[1])
        return (-s / t, -t, p[0])
    best = min((p for p in products if sum(p[1])), key=key)
    assert lines[0].startswith("1. " + best[0] + " |")
