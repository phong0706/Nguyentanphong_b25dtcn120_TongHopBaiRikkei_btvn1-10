import time


def route_key(origin, dest):
    """Khóa tuyến đã chuẩn hóa: không phân biệt hoa thường, bỏ khoảng trắng hai đầu."""
    return (origin.strip().lower(), dest.strip().lower())


def _chuan_hoa(trips):
    """Đổi danh sách (mã, đi, đến, chỗ) thành các bản ghi list đã chuẩn hóa.
    Bản ghi là list để sửa được số chỗ khi giữ chỗ."""
    return [[ma.strip().upper(), dd.strip().lower(), dn.strip().lower(), int(ghe)]
            for ma, dd, dn, ghe in trips]


class SearchV1:
    """Giải pháp 1: giữ một list chuyến. Mỗi lần tìm hay giữ chỗ đều duyệt mọi chuyến."""

    def __init__(self, trips):
        self._trips = _chuan_hoa(trips)

    def find(self, origin, dest):
        """Trả về danh sách (mã chuyến, số chỗ) còn chỗ trên tuyến, theo thứ tự chuyến."""
        key = route_key(origin, dest)
        return [(t[0], t[3]) for t in self._trips if (t[1], t[2]) == key and t[3] > 0]

    def book(self, trip_id, qty):
        """Giữ qty chỗ, trả về số chỗ còn lại. Lỗi thì ném ValueError và không đổi dữ liệu."""
        if not 1 <= qty <= 5:
            raise ValueError("Số vé phải từ 1 đến 5")
        ma = trip_id.strip().upper()
        for t in self._trips:                    # Duyệt từng chuyến để tìm mã
            if t[0] == ma:
                if qty > t[3]:
                    raise ValueError(f"Chuyến {ma} chỉ còn {t[3]} chỗ")
                t[3] -= qty
                return t[3]
        raise ValueError(f"Không có chuyến {ma}")

    def snapshot(self):
        """Trạng thái hiện tại dạng [(mã, đi, đến, chỗ)], theo thứ tự chuyến."""
        return [(t[0], t[1], t[2], t[3]) for t in self._trips]


class SearchV2:
    """Giải pháp 2: index theo tuyến (route -> các chuyến) và theo mã (mã -> chuyến).
    Tìm chỉ xem chuyến cùng tuyến; giữ chỗ tra thẳng bằng mã."""

    def __init__(self, trips):
        self._trips = _chuan_hoa(trips)     # Giữ thứ tự chuyến để snapshot
        self._by_id = {}                    # mã -> bản ghi
        self._routes = {}                   # (đi, đến) -> danh sách bản ghi, giữ thứ tự chuyến
        for chuyen in self._trips:
            self._by_id[chuyen[0]] = chuyen
            self._routes.setdefault((chuyen[1], chuyen[2]), []).append(chuyen)

    def find(self, origin, dest):
        """Trả về danh sách (mã chuyến, số chỗ) còn chỗ trên tuyến, theo thứ tự chuyến."""
        bucket = self._routes.get(route_key(origin, dest), [])
        return [(chuyen[0], chuyen[3]) for chuyen in bucket if chuyen[3] > 0]

    def book(self, trip_id, qty):
        """Giữ qty chỗ, trả về số chỗ còn lại. Lỗi thì ném ValueError và không đổi dữ liệu."""
        if not 1 <= qty <= 5:
            raise ValueError("Số vé phải từ 1 đến 5")
        ma = trip_id.strip().upper()
        chuyen = self._by_id.get(ma)        # Tra dict, O(1)
        if chuyen is None:
            raise ValueError(f"Không có chuyến {ma}")
        if qty > chuyen[3]:
            raise ValueError(f"Chuyến {ma} chỉ còn {chuyen[3]} chỗ")
        chuyen[3] -= qty
        return chuyen[3]

    def snapshot(self):
        """Trạng thái hiện tại dạng [(mã, đi, đến, chỗ)], theo thứ tự chuyến."""
        return [(t[0], t[1], t[2], t[3]) for t in self._trips]


class Station:
    """Quầy bán vé. Giữ đối tượng tìm kiếm hiện đang dùng ở thuộc tính search."""

    def __init__(self, search):
        self.search = search


def make_station(cls):
    """Quầy mẫu 6 chuyến, dùng giải pháp cls (SearchV1 hoặc SearchV2)."""
    trips = [
        ("VX101", "Hà Nội", "Sa Pa", 4),
        ("VX102", "Hà Nội", "Hải Phòng", 9),
        ("VX103", "Hà Nội", "Sa Pa", 0),
        ("VX104", "Hà Nội", "Sa Pa", 12),
        ("VX105", "Sa Pa", "Hà Nội", 6),
        ("VX106", "Hải Phòng", "Hà Nội", 2),
    ]
    return Station(cls(trips))


def workload(cls, n):
    """Tạo n chuyến, mỗi chuyến một tuyến riêng. Với mỗi chuyến: tìm một lần và giữ một chỗ."""
    trips = [("T%d" % i, "A%d" % i, "B", 1) for i in range(n)]
    search = cls(trips)
    for i in range(n):
        search.find("A%d" % i, "B")
        search.book("T%d" % i, 1)
    return n


def _do_lau_ms(cls, n):
    """Đo thời gian workload(cls, n), tính bằng mili giây, làm tròn một chữ số thập phân."""
    bat_dau = time.perf_counter()
    workload(cls, n)
    return round((time.perf_counter() - bat_dau) * 1000, 1)


def benchmark(sizes=(2000, 4000, 8000)):
    """Đo hai giải pháp với từng n. Trả về danh sách (n, ms giải pháp 1, ms giải pháp 2)."""
    rows = []
    for n in sizes:
        rows.append((n, _do_lau_ms(SearchV1, n), _do_lau_ms(SearchV2, n)))
    return rows


def find_message(station, origin, dest):
    """Trả về dòng thông báo kết quả tìm chuyến."""
    ket_qua = station.search.find(origin, dest)
    if not ket_qua:
        return f"Không có chuyến còn chỗ từ {origin.strip()} đến {dest.strip()}"
    return "Còn chỗ: " + ", ".join(f"{ma} ({cho} chỗ)" for ma, cho in ket_qua)


def book_ticket(station, trip_id, qty_text):
    """Đọc số vé từ chuỗi, giữ chỗ. Trả về (mã chuyến đã chuẩn hóa, số chỗ còn lại)."""
    try:
        qty = int(qty_text.strip())
    except ValueError:
        raise ValueError("Số vé phải từ 1 đến 5")
    ma = trip_id.strip().upper()
    con_lai = station.search.book(ma, qty)
    return ma, con_lai


def switch(station, cls):
    """Đổi giải pháp, giữ nguyên chuyến và số chỗ hiện tại."""
    station.search = cls(station.search.snapshot())