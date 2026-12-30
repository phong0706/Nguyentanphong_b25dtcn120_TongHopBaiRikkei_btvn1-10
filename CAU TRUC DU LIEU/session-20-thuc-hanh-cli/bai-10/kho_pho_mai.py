"""Kho phô mai tự làm của Pizza 4P's, xuất theo hạn dùng sớm nhất: viết lại bản cũ duyệt cả kho, giữ nguyên kết quả và lỗi."""
from bisect import bisect_left, bisect_right, insort
import random
import timeit


def make_rows():
    """Có sẵn. Dữ liệu mẫu: (hạn dùng, mã lô, số phần còn)."""
    return [("2027-01-05", "LO100001", 20), ("2027-01-03", "LO100002", 8), ("2027-01-08", "LO100003", 15),
            ("2027-01-05", "LO100004", 6), ("2027-01-12", "LO100005", 30)]


def check_lot(text):
    """Có sẵn. Mã lô dạng LO và 6 chữ số (không phân biệt hoa thường); trả mã viết hoa."""
    c = text.strip().upper()
    if len(c) != 8 or c[:2] != "LO" or not c[2:].isdigit():
        raise ValueError("Mã lô phải có dạng LO và 6 chữ số")
    return c


def check_date(text):
    """Có sẵn. Ngày dạng YYYY-MM-DD (tháng 01-12, ngày 01-31); trả chuỗi đã bỏ khoảng trắng."""
    t = text.strip()
    p = t.split("-")
    if len(t) != 10 or len(p) != 3 or not all(x.isdigit() for x in p) or len(p[0]) != 4 \
            or not 1 <= int(p[1]) <= 12 or not 1 <= int(p[2]) <= 31:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD")
    return t


def check_qty(text):
    """Có sẵn. Số phần nguyên từ 1 đến 1000; trả int."""
    t = text.strip()
    if not t.isdigit() or not 1 <= int(t) <= 1000:
        raise ValueError("Số phần phải là số nguyên từ 1 đến 1000")
    return int(t)


class SlowPantry:
    """Có sẵn. Bản cũ: đúng nhưng chậm. Kho xếp theo (hạn dùng, mã lô); mọi thao tác duyệt cả kho."""

    def __init__(self, rows=()):
        self.rows = sorted([list(r) for r in rows])

    def add(self, lot, date_text, qty_text):
        """Có sẵn. Nhập lô (kiểm tra theo thứ tự: mã, trùng mã, hạn dùng, số phần); trả mã."""
        c = check_lot(lot)
        for row in self.rows:
            if row[1] == c:
                raise ValueError("Mã lô đã có: " + c)
        d, q = check_date(date_text), check_qty(qty_text)
        self.rows.append([d, c, q])
        self.rows.sort()
        return c

    def expire(self, today_text):
        """Có sẵn. Bỏ mọi lô có hạn dùng trước ngày today (đúng ngày today vẫn dùng được); trả số lô đã bỏ."""
        d = check_date(today_text)
        keep = [row for row in self.rows if row[0] >= d]
        removed = len(self.rows) - len(keep)
        self.rows = keep
        return removed

    def take(self, today_text, qty_text):
        """Có sẵn. Bỏ lô hết hạn, rồi xuất qty phần từ các lô hạn sớm nhất; lô về 0 thì bỏ khỏi kho. Trả list (mã lô, số phần lấy)."""
        d, q = check_date(today_text), check_qty(qty_text)
        self.expire(d)
        available = sum(row[2] for row in self.rows)
        if available < q:
            raise ValueError("Chỉ còn %d phần dùng được" % available)
        out = []
        for row in self.rows:
            if q == 0:
                break
            got = min(q, row[2])
            row[2] -= got
            q -= got
            out.append((row[1], got))
        self.rows = [row for row in self.rows if row[2] > 0]
        return out

    def count_until(self, date_text):
        """Có sẵn. Số lô có hạn dùng đến hết ngày date (gồm cả ngày date)."""
        d = check_date(date_text)
        return sum(1 for row in self.rows if row[0] <= d)

    def total(self):
        """Có sẵn. Tổng số phần trong kho."""
        return sum(row[2] for row in self.rows)

    def listing(self):
        """Có sẵn. Toàn bộ kho: list (hạn dùng, mã lô, số phần)."""
        return [tuple(row) for row in self.rows]


class Pantry:
    """Bản mới: cùng kết quả và cùng lỗi với SlowPantry, nhưng không duyệt cả kho."""

    def __init__(self, rows=()):
        # Tự thiết kế cách lưu (xem PHAN_TICH.md mục 4); nạp sẵn các lô trong rows.
        raise NotImplementedError

    def add(self, lot, date_text, qty_text):
        """Nhập lô; trả mã."""
        raise NotImplementedError

    def expire(self, today_text):
        """Bỏ lô hết hạn: các lô này nằm liền nhau ở đầu kho; chỉ đi qua các lô bị bỏ."""
        raise NotImplementedError

    def take(self, today_text, qty_text):
        """Xuất theo hạn dùng sớm nhất; chỉ đi qua các lô được lấy."""
        raise NotImplementedError

    def count_until(self, date_text):
        """Số lô có hạn dùng đến hết ngày date: một lần bisect."""
        raise NotImplementedError

    def total(self):
        """Tổng số phần trong kho."""
        raise NotImplementedError

    def listing(self):
        """Toàn bộ kho: list (hạn dùng, mã lô, số phần)."""
        raise NotImplementedError


def fake_rows(rng, count):
    """Có sẵn. count lô giả trong năm 2027, mỗi lô 1 đến 40 phần."""
    return [("2027-%02d-%02d" % (rng.randint(1, 12), rng.randint(1, 28)), "LO%06d" % k, rng.randint(1, 40)) for k in range(count)]


def benchmark(sizes=(2000, 4000, 8000), rounds=300):
    """Mỗi n một dòng (n, ms bản cũ, ms bản mới) cho cùng rounds lượt (nhập lô, xuất 3 phần, đếm lô); hạt giống 20."""
    raise NotImplementedError
