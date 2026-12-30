"""Sao kê tài khoản BIDV theo ngày: sổ giao dịch luôn xếp theo ngày; tra khoảng ngày bằng bisect; đo so với cách duyệt cả sổ."""
from bisect import bisect_left, bisect_right
import random
import timeit


def make_rows():
    """Có sẵn. Dữ liệu mẫu: list (ngày, mã, số tiền, nội dung) xếp theo ngày; cùng ngày theo thứ tự phát sinh."""
    return [("2026-12-01", "GD0001", 15000000, "Nhận lương"), ("2026-12-01", "GD0002", -350000, "Thanh toán điện"),
            ("2026-12-03", "GD0003", -1200000, "Chuyển khoản"), ("2026-12-05", "GD0004", -89000, "Mua sắm online"),
            ("2026-12-05", "GD0005", 2000000, "Nhận chuyển khoản"), ("2026-12-05", "GD0006", -45000, "Cà phê"),
            ("2026-12-08", "GD0007", -5000000, "Gửi tiết kiệm"), ("2026-12-10", "GD0008", -150000, "Nạp điện thoại")]


def money(value):
    """Có sẵn. -350000 -> "-350.000đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def check_date(text):
    """Có sẵn. Ngày dạng YYYY-MM-DD (tháng 01-12, ngày 01-31); trả chuỗi đã bỏ khoảng trắng."""
    t = text.strip()
    p = t.split("-")
    if len(t) != 10 or len(p) != 3 or not all(x.isdigit() for x in p) or len(p[0]) != 4 \
            or not 1 <= int(p[1]) <= 12 or not 1 <= int(p[2]) <= 31:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD")
    return t


def period_scan(rows, start, end):
    """Có sẵn. Bản cũ: duyệt cả sổ, trả các giao dịch có start <= ngày <= end."""
    return [r for r in rows if start <= r[0] <= end]


class Statement:
    """Sổ giao dịch luôn xếp theo ngày; dates là list ngày song song với rows (dates[i] == rows[i][0])."""

    def __init__(self, rows=()):
        self.rows = list(rows)
        self.dates = [r[0] for r in self.rows]
        self.next_no = len(self.rows) + 1

    def add(self, date_text, amount_text, note):
        """Thêm giao dịch; cùng ngày thì đứng sau các giao dịch đã có của ngày đó. Trả (mã mới, vị trí đã chèn)."""
        raise NotImplementedError

    def bounds(self, start_text, end_text):
        """Trả (vị trí đầu, vị trí sau cuối) của khoảng ngày [start, end] (gồm cả hai đầu). Dùng bisect, không vòng lặp."""
        raise NotImplementedError

    def period(self, start_text, end_text):
        """Các giao dịch trong khoảng ngày (list MỚI)."""
        raise NotImplementedError

    def summary(self, start_text, end_text):
        """Trả (số giao dịch, tổng tiền vào, tổng tiền ra) trong khoảng ngày; tiền ra là số âm."""
        raise NotImplementedError


def fake_rows(rng, count):
    """Có sẵn. Sổ giả: count giao dịch trong năm 2026, xếp theo ngày."""
    days = sorted("2026-%02d-%02d" % (rng.randint(1, 12), rng.randint(1, 28)) for _ in range(count))
    return [(d, "GD%06d" % k, rng.choice((-1, 1)) * rng.randint(1, 500) * 1000, "x") for k, d in enumerate(days)]


def benchmark(sizes=(20000, 40000, 80000), queries=200):
    """Mỗi n một dòng (n, ms duyệt cả sổ, ms bisect) cho cùng queries khoảng ngày ngẫu nhiên; hạt giống 20."""
    raise NotImplementedError
