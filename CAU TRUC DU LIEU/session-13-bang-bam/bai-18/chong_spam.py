"""Chặn yêu cầu đặt xe dồn dập (spam) theo từng khách trên máy chủ Xanh SM."""
from collections import deque


class RateLimiter:
    def __init__(self, limit, window):
        # Kiểm tra tham số; tự chọn các thuộc tính lưu dữ liệu.
        raise NotImplementedError

    def allow(self, customer, t):
        """True nếu khách được gửi thêm yêu cầu tại giây t (chưa đủ limit yêu cầu được nhận trong window giây gần nhất)."""
        raise NotImplementedError


def blocked_report(requests, limit, window):
    """Các dòng báo cáo: khách bị chặn và số yêu cầu bị chặn, theo thứ tự lần bị chặn đầu tiên."""
    raise NotImplementedError


if __name__ == "__main__":
    requests = [("KH01", 0), ("KH01", 10), ("KH02", 15), ("kh01 ", 20), ("KH01", 30), ("KH01", 59),
                ("KH01", 60), ("KH02", 61), ("KH01", 61), ("KH01", 70)]
    limiter = RateLimiter(3, 60)
    print([limiter.allow(c, t) for c, t in requests])
    for line in blocked_report(requests, 3, 60):
        print(line)
    try:
        r = RateLimiter(3, 60)
        r.allow("KH01", 5)
        r.allow("KH02", 4)
    except ValueError as error:
        print("Từ chối:", error)
