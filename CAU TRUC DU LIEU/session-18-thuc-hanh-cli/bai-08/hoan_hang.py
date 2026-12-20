"""Hàng chờ xử lý yêu cầu hoàn hàng của Lazada: hai giải pháp xếp ưu tiên nhiều tiêu chí, đổi giải pháp, đo so sánh."""
import random
import timeit


def make_queue():
    """Có sẵn. Dữ liệu mẫu: list (mã, khách VIP, số ngày chờ, giá trị đơn nghìn đồng) theo thứ tự gửi yêu cầu."""
    return [("RT1001", False, 5, 450), ("RT1002", True, 2, 1200), ("RT1003", False, 5, 980),
            ("RT1004", True, 2, 1200), ("RT1005", False, 7, 150), ("RT1006", True, 4, 300)]


def comes_first(x, y):
    """True nếu yêu cầu x đứng trước hoặc ngang y: VIP trước, chờ lâu trước, giá trị lớn trước, mã nhỏ trước.

    So từng tiêu chí bằng if, không dựng tuple khóa.
    """
    raise NotImplementedError


def rank_v1(queue):
    """Giải pháp 1: Merge sort tự viết dùng comes_first; trả list MỚI theo thứ tự ưu tiên, không sửa queue."""
    raise NotImplementedError


def rank_v2(queue):
    """Giải pháp 2: cùng kết quả với rank_v1 bằng một lần sorted với khóa tuple (không dùng reverse)."""
    raise NotImplementedError


def choose(which):
    """Trả hàm xếp của giải pháp which ("1" hoặc "2")."""
    raise NotImplementedError


def add_request(queue, code, vip_text, days_text, value_text):
    """Thêm yêu cầu vào cuối; trả mã. Kiểm tra theo thứ tự: mã (RT và 4 chữ số), trùng mã, VIP (c/k), số ngày (0-60), giá trị (1-100000)."""
    raise NotImplementedError


def process(queue, k_text, rank):
    """Xử lý k yêu cầu đầu theo thứ tự ưu tiên (rank là rank_v1 hoặc rank_v2): xóa khỏi queue, trả list đã xử lý.

    Các yêu cầu còn lại giữ thứ tự gửi.
    """
    raise NotImplementedError


def make_fake_queue(rng, count):
    """Có sẵn. Hàng chờ giả count yêu cầu."""
    return [("RT%06d" % k, rng.random() < 0.2, rng.randint(0, 30), rng.randint(1, 50) * 50) for k in range(count)]


def benchmark(sizes=(5000, 10000, 20000)):
    """Mỗi n một dòng (n, ms giải pháp 1, ms giải pháp 2): xếp hàng chờ giả n yêu cầu (hạt giống 8)."""
    raise NotImplementedError
