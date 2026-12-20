"""Tìm k tài xế gần nhất cho một đơn giao hàng Ahamove: hai giải pháp cùng kết quả, đo so sánh."""
import random
import timeit


def make_drivers():
    """Có sẵn. Dữ liệu mẫu: list [mã tài xế, khoảng cách tới điểm lấy hàng (mét)]."""
    return [["AH201", 1800], ["AH202", 650], ["AH203", 3200], ["AH204", 650], ["AH205", 120], ["AH206", 940]]


def add_driver(drivers, code, distance_text):
    """Thêm tài xế đang rảnh; mã AH + 3 chữ số, không trùng; khoảng cách nguyên 0 đến 20000; trả mã."""
    raise NotImplementedError


def check_k(drivers, k_text):
    """Có sẵn. k là số nguyên từ 1 đến min(10, số tài xế); trả k."""
    m = min(10, len(drivers))
    t = k_text.strip()
    if not t.isdigit() or not 1 <= int(t) <= m:
        raise ValueError("Số tài xế phải từ 1 đến %d" % m)
    return int(t)


def nearest_v1(drivers, k_text):
    """Giải pháp 1: k tài xế gần nhất [mã, mét], gần trước, cùng khoảng cách theo mã; không sửa drivers."""
    raise NotImplementedError


def nearest_v2(drivers, k_text):
    """Giải pháp 2: cùng kết quả với giải pháp 1; không xếp cả danh sách."""
    raise NotImplementedError


def benchmark(sizes=(1000, 2000, 4000), k="5"):
    """Mỗi n một dòng (n, ms giải pháp 1, ms giải pháp 2) trên n tài xế ngẫu nhiên (hạt giống 8)."""
    raise NotImplementedError
