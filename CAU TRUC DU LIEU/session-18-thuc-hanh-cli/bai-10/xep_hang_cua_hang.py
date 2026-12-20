"""Báo cáo xếp hạng cửa hàng theo nhiều tiêu chí của Thế Giới Di Động: viết lại bản cũ chậm, giữ nguyên kết quả và lỗi."""
import random
import timeit

FIELDS = {"doanh thu": 2, "số đơn": 3, "hài lòng": 4, "tỉnh": 1}
ALLOWED = ("doanh thu giảm", "số đơn giảm", "hài lòng giảm", "tỉnh tăng")


def make_stores():
    """Có sẵn. Dữ liệu mẫu: list [mã, tỉnh, doanh thu (triệu đồng), số đơn, điểm hài lòng] theo mã tăng dần."""
    return [["TG01", "Hà Nội", 820, 410, 4.6], ["TG02", "TP.HCM", 1250, 520, 4.4], ["TG03", "Đà Nẵng", 820, 390, 4.8],
            ["TG04", "TP.HCM", 960, 520, 4.6], ["TG05", "Cần Thơ", 540, 300, 4.8], ["TG06", "Hà Nội", 960, 450, 4.5]]


def make_fake_stores(rng, count):
    """Có sẵn. count cửa hàng giả, theo mã tăng dần."""
    return [["T%05d" % k, rng.choice(["Hà Nội", "TP.HCM", "Đà Nẵng", "Cần Thơ"]), rng.randint(1, 60) * 20,
             rng.randint(1, 40) * 10, rng.randint(40, 50) / 10] for k in range(count)]


def parse_criteria(text):
    """Có sẵn. Tách tiêu chí cách nhau bằng dấu phẩy (bỏ khoảng trắng, không phân biệt hoa thường, bỏ phần rỗng); báo sai, lặp, rỗng."""
    result = []
    for part in text.split(","):
        c = " ".join(part.split()).lower()
        if not c:
            continue
        if c not in ALLOWED:
            raise ValueError("Tiêu chí không hợp lệ: " + c)
        if c in result:
            raise ValueError("Tiêu chí bị lặp: " + c)
        result.append(c)
    if not result:
        raise ValueError("Cần ít nhất một tiêu chí")
    return result


class SlowReport:
    """Có sẵn. Bản cũ: đúng nhưng chậm. Bằng nhau ở mọi tiêu chí thì mã nhỏ trước."""

    def __init__(self, stores):
        self.stores = stores

    def rank(self, criteria_text):
        """Có sẵn. List MỚI xếp theo các tiêu chí (đầu list là tiêu chí chính)."""
        criteria = parse_criteria(criteria_text) + ["mã tăng"]
        rows = [s[:] for s in self.stores]
        for c in reversed(criteria):  # mỗi tiêu chí một lượt Bubble sort ổn định trên cả bảng
            field, direction = c.rsplit(" ", 1)
            k = 0 if field == "mã" else FIELDS[field]
            for i in range(len(rows) - 1):
                for j in range(len(rows) - 1 - i):
                    a, b = rows[j][k], rows[j + 1][k]
                    if (a < b) if direction == "giảm" else (a > b):
                        rows[j], rows[j + 1] = rows[j + 1], rows[j]
        return rows

    def top(self, criteria_text, k_text):
        """Có sẵn. k cửa hàng đầu bảng xếp hạng (k từ 1 đến số cửa hàng); kiểm tra tiêu chí trước, k sau."""
        rows = self.rank(criteria_text)
        k = k_text.strip()
        if not k.isdigit() or not 1 <= int(k) <= len(rows):
            raise ValueError("Số cửa hàng phải từ 1 đến %d" % len(rows))
        return rows[:int(k)]

    def update(self, code, revenue_text, orders_text):
        """Có sẵn. Cập nhật doanh thu và số đơn của cửa hàng; trả mã."""
        c = code.strip().upper()
        found = [s for s in self.stores if s[0] == c]
        if not found:
            raise ValueError("Không có cửa hàng " + c)
        r, o = revenue_text.strip(), orders_text.strip()
        if not r.isdigit() or int(r) > 100000:
            raise ValueError("Doanh thu phải là số nguyên từ 0 đến 100000 (triệu đồng)")
        if not o.isdigit() or int(o) > 100000:
            raise ValueError("Số đơn phải là số nguyên từ 0 đến 100000")
        found[0][2], found[0][3] = int(r), int(o)
        return c


class Report:
    """Bản mới: cùng giao diện, cùng kết quả và cùng thông báo lỗi với SlowReport; rank tốn O(n log n) với mỗi bộ tiêu chí."""

    def __init__(self, stores):
        self.stores = stores
        # Có thể thêm thuộc tính phụ nếu cần (không được tạo SlowReport bên trong).

    def rank(self, criteria_text):
        """List MỚI xếp theo các tiêu chí; một lần sorted với khóa tuple dựng từ tiêu chí, phần cuối là mã."""
        raise NotImplementedError

    def top(self, criteria_text, k_text):
        """k cửa hàng đầu bảng xếp hạng; kiểm tra tiêu chí trước, k sau."""
        raise NotImplementedError

    def update(self, code, revenue_text, orders_text):
        """Cập nhật doanh thu và số đơn của cửa hàng; trả mã."""
        raise NotImplementedError


def benchmark(sizes=(250, 500, 1000)):
    """Mỗi n một dòng (n, ms bản cũ, ms bản mới): xếp n cửa hàng giả theo "doanh thu giảm, hài lòng giảm" (hạt giống 10)."""
    raise NotImplementedError
