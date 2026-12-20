"""Tìm và giữ chỗ vé xe khách theo tuyến cho Vexere, hai giải pháp cùng giao diện."""
import random
import timeit


def route_key(origin, dest):
    """Có sẵn. Khóa tuyến: tên điểm bỏ khoảng trắng hai đầu, chữ thường."""
    return (origin.strip().lower(), dest.strip().lower())


class SearchV1:
    """Giải pháp 1. Lỗi: "Không có chuyến <MÃ>", "Chuyến <MÃ> chỉ còn <k> chỗ", "Số vé phải từ 1 đến 5"."""

    def __init__(self, trips):
        self._trips = [[t[0], route_key(t[1], t[2]), t[3]] for t in trips]

    def find(self, origin, dest):
        """List (mã chuyến, số chỗ) còn chỗ của tuyến, theo thứ tự chuyến."""
        raise NotImplementedError

    def book(self, trip_id, qty):
        """Giữ qty chỗ; trả số chỗ còn lại."""
        raise NotImplementedError

    def snapshot(self):
        """List (mã, điểm đi, điểm đến, số chỗ) theo thứ tự chuyến (tên điểm ở dạng khóa)."""
        raise NotImplementedError


class SearchV2:
    """Giải pháp 2: cùng giao diện và thông báo với SearchV1."""

    def __init__(self, trips):
        # trips: list (mã chuyến, điểm đi, điểm đến, số chỗ). Tự chọn cách lưu.
        raise NotImplementedError

    def find(self, origin, dest):
        """List (mã chuyến, số chỗ) còn chỗ của tuyến, theo thứ tự chuyến."""
        raise NotImplementedError

    def book(self, trip_id, qty):
        """Giữ qty chỗ; trả số chỗ còn lại."""
        raise NotImplementedError

    def snapshot(self):
        """List (mã, điểm đi, điểm đến, số chỗ) theo thứ tự chuyến (tên điểm ở dạng khóa)."""
        raise NotImplementedError


class Station:
    """Có sẵn. Quầy bán vé: đối tượng tìm kiếm đang dùng."""

    def __init__(self, search):
        self.search = search


def make_station(cls=SearchV1):
    """Có sẵn. Dữ liệu mẫu: 6 chuyến."""
    return Station(cls([("VX101", "Hà Nội", "Sa Pa", 4), ("VX102", "Hà Nội", "Hải Phòng", 20), ("VX103", "hà nội ", "Sa Pa", 0),
                        ("VX104", "Hà Nội", "Sa Pa", 12), ("VX105", "Sa Pa", "Hà Nội", 9), ("VX106", "Hà Nội", "Ninh Bình", 2)]))


def find_message(station, origin, dest):
    """Dòng kết quả tìm chuyến."""
    raise NotImplementedError


def book_ticket(station, trip_text, qty_text):
    """Giữ chỗ từ dữ liệu nhập; trả (mã chuyến, số chỗ còn)."""
    raise NotImplementedError


def switch(station, cls):
    """Đổi giải pháp, giữ nguyên chuyến và số chỗ."""
    raise NotImplementedError


def workload(cls, n):
    """Có sẵn. n chuyến trên n // 10 tuyến; n lần tìm và n lần giữ chỗ."""
    rng = random.Random(7)
    trips = [("T%06d" % i, "A%d" % (i % (n // 10)), "B", 50) for i in range(n)]
    s = cls(trips)
    for i in range(n):
        s.find("A%d" % rng.randrange(n // 10), "B")
        s.book("T%06d" % rng.randrange(n), 1)


def benchmark(sizes):
    """Mỗi n: (n, ms giải pháp 1, ms giải pháp 2) của workload."""
    raise NotImplementedError
