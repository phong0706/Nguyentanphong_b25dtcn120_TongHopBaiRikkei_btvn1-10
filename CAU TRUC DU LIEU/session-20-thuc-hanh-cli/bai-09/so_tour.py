"""Sổ lịch khởi hành tour Vietravel: viết lại bản cũ duyệt tuần tự bằng tìm kiếm nhị phân, giữ nguyên kết quả và lỗi."""
from bisect import bisect_left, bisect_right, insort
import random
import timeit


def make_rows():
    """Có sẵn. Dữ liệu mẫu: (ngày khởi hành, mã tour, số chỗ còn)."""
    return [("2027-01-05", "VT0003", 12), ("2027-01-05", "VT0001", 0), ("2027-01-12", "VT0004", 4),
            ("2027-01-19", "VT0002", 20), ("2027-01-26", "VT0005", 2), ("2027-02-02", "VT0006", 30)]


def check_code(text):
    """Có sẵn. Mã tour dạng VT và 4 chữ số (không phân biệt hoa thường); trả mã viết hoa."""
    c = text.strip().upper()
    if len(c) != 6 or c[:2] != "VT" or not c[2:].isdigit():
        raise ValueError("Mã tour phải có dạng VT và 4 chữ số")
    return c


def check_date(text):
    """Có sẵn. Ngày dạng YYYY-MM-DD (tháng 01-12, ngày 01-31); trả chuỗi đã bỏ khoảng trắng."""
    t = text.strip()
    p = t.split("-")
    if len(t) != 10 or len(p) != 3 or not all(x.isdigit() for x in p) or len(p[0]) != 4 \
            or not 1 <= int(p[1]) <= 12 or not 1 <= int(p[2]) <= 31:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD")
    return t


def check_seats(text):
    """Có sẵn. Số chỗ nguyên từ 1 đến 60 (khi thêm tour, đặt chỗ, tìm tour); trả int."""
    t = text.strip()
    if not t.isdigit() or not 1 <= int(t) <= 60:
        raise ValueError("Số chỗ phải là số nguyên từ 1 đến 60")
    return int(t)


class SlowTourBook:
    """Có sẵn. Bản cũ: đúng nhưng chậm. Lịch xếp theo (ngày, mã); mọi thao tác duyệt từ đầu danh sách."""

    def __init__(self, rows=()):
        self.rows = sorted([list(r) for r in rows])

    def add(self, date_text, code, seats_text):
        """Có sẵn. Thêm tour (kiểm tra theo thứ tự: mã, trùng mã, ngày, số chỗ); trả mã."""
        c = check_code(code)
        for row in self.rows:
            if row[1] == c:
                raise ValueError("Mã tour đã có: " + c)
        d, s = check_date(date_text), check_seats(seats_text)
        self.rows.append([d, c, s])
        self.rows.sort()
        return c

    def book(self, code, seats_text):
        """Có sẵn. Đặt chỗ; trả số chỗ còn lại."""
        c, k = check_code(code), check_seats(seats_text)
        for row in self.rows:
            if row[1] == c:
                if row[2] < k:
                    raise ValueError("Tour %s chỉ còn %d chỗ" % (c, row[2]))
                row[2] -= k
                return row[2]
        raise ValueError("Không có tour: " + c)

    def next_tour(self, date_text, seats_text):
        """Có sẵn. Tour đầu tiên (theo ngày, rồi mã) khởi hành từ ngày date trở đi và còn ít nhất seats chỗ; không có thì None."""
        d, k = check_date(date_text), check_seats(seats_text)
        for row in self.rows:
            if row[0] >= d and row[2] >= k:
                return tuple(row)
        return None

    def count_between(self, start_text, end_text):
        """Có sẵn. Số tour khởi hành từ start đến end (gồm cả hai đầu)."""
        a, b = check_date(start_text), check_date(end_text)
        if a > b:
            raise ValueError("Khoảng ngày không hợp lệ: %s - %s" % (a, b))
        return sum(1 for row in self.rows if a <= row[0] <= b)

    def listing(self):
        """Có sẵn. Toàn bộ lịch: list (ngày, mã, số chỗ còn)."""
        return [tuple(row) for row in self.rows]


class TourBook:
    """Bản mới: cùng kết quả và cùng thông báo lỗi với SlowTourBook, nhưng không duyệt từ đầu danh sách."""

    def __init__(self, rows=()):
        # Tự thiết kế cách lưu (xem PHAN_TICH.md mục 4); nạp sẵn các tour trong rows.
        raise NotImplementedError

    def add(self, date_text, code, seats_text):
        """Thêm tour; trả mã."""
        raise NotImplementedError

    def book(self, code, seats_text):
        """Đặt chỗ; trả số chỗ còn lại."""
        raise NotImplementedError

    def next_tour(self, date_text, seats_text):
        """Tour đầu tiên từ ngày date còn ít nhất seats chỗ: nhảy thẳng tới ngày date bằng bisect rồi đi tiếp."""
        raise NotImplementedError

    def count_between(self, start_text, end_text):
        """Số tour từ start đến end (gồm cả hai đầu): hiệu hai vị trí bisect."""
        raise NotImplementedError

    def listing(self):
        """Toàn bộ lịch: list (ngày, mã, số chỗ còn)."""
        raise NotImplementedError


def fake_rows(rng, count):
    """Có sẵn. count tour giả trong năm 2027, mỗi tour 0 đến 40 chỗ còn."""
    return [("2027-%02d-%02d" % (rng.randint(1, 12), rng.randint(1, 28)), "VT%04d" % k, rng.randint(0, 40)) for k in range(count)]


def benchmark(sizes=(2500, 5000, 10000), queries=300):
    """Mỗi n một dòng (n, ms bản cũ, ms bản mới) cho cùng queries lượt (tìm tour, đếm tour, đặt 1 chỗ); hạt giống 20."""
    raise NotImplementedError
