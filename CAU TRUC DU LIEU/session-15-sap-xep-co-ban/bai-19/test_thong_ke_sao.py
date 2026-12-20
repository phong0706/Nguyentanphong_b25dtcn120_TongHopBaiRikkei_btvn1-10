import random
import time
from thong_ke_sao import invalid_entries, sort_ratings, median_rating, histogram


def test_sap_xep_va_bo_gia_tri_sai():
    data = [5, 4, 5, 3, 6, 5, 1, "5", 4, True, 5, 2, 4.0, 0, -3]
    snapshot = list(data)
    assert sort_ratings(data) == [1, 2, 3, 4, 4, 5, 5, 5, 5]
    assert data == snapshot


def test_dong_gia_tri_sai():
    assert invalid_entries([5, 6, "5", True, 4.0]) == ["Vị trí 1: 6 không hợp lệ", "Vị trí 2: '5' không hợp lệ",
                                                     "Vị trí 3: True không hợp lệ", "Vị trí 4: 4.0 không hợp lệ"]


def test_trung_vi():
    assert median_rating([5, 1, 3]) == 3
    assert median_rating([5, 1, 3, 4]) == 3
    assert median_rating([5]) == 5
    assert median_rating([]) == "Chưa có đánh giá" and median_rating([0, "4"]) == "Chưa có đánh giá"


def test_bieu_do():
    assert histogram([5, 5, 4, 1]) == ["5 sao: 2 (50.0%)", "4 sao: 1 (25.0%)", "3 sao: 0 (0.0%)",
                                        "2 sao: 0 (0.0%)", "1 sao: 1 (25.0%)"]
    assert histogram([]) == ["%d sao: 0 (0.0%%)" % s for s in range(5, 0, -1)]


def test_300000_luot():
    rng = random.Random(19)
    data = [rng.randint(1, 5) for _ in range(300000)]
    start = time.perf_counter()
    out = sort_ratings(data)
    med = median_rating(data)
    assert time.perf_counter() - start < 1, "quá chậm với 300.000 lượt"
    assert out == sorted(data) and med == sorted(data)[(len(data) - 1) // 2]
