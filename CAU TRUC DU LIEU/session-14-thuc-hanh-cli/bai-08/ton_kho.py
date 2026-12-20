"""Sổ tồn kho theo mã SKU của Coolmate, hai giải pháp cùng giao diện."""
import timeit


class StockV1:
    """Giải pháp 1. Lỗi: "Không có mã <SKU>", "Không đủ hàng <SKU> (còn <k>)"."""

    def __init__(self):
        self._rows = []                        # list các cặp [sku, số lượng]

    def add(self, sku, qty):
        """Nhập kho qty cái; trả tồn mới."""
        raise NotImplementedError

    def take(self, sku, qty):
        """Xuất kho qty cái; trả tồn còn lại."""
        raise NotImplementedError

    def qty(self, sku):
        """Tồn của mã; mã chưa từng nhập thì báo lỗi."""
        raise NotImplementedError

    def size(self):
        """Số mã SKU khác nhau."""
        raise NotImplementedError

    def pairs(self):
        """List (sku, tồn) theo thứ tự bất kỳ."""
        raise NotImplementedError


class StockV2:
    """Giải pháp 2: bảng băm chaining tự cài (không dùng dict, set), giữ hệ số tải không quá 0,75."""

    def __init__(self):
        self._capacity = 8
        self._buckets = [[] for _ in range(8)]
        self._size = 0

    def add(self, sku, qty):
        """Nhập kho qty cái; trả tồn mới."""
        raise NotImplementedError

    def take(self, sku, qty):
        """Xuất kho qty cái; trả tồn còn lại."""
        raise NotImplementedError

    def qty(self, sku):
        """Tồn của mã; mã chưa từng nhập thì báo lỗi."""
        raise NotImplementedError

    def size(self):
        """Số mã SKU khác nhau."""
        raise NotImplementedError

    def pairs(self):
        """List (sku, tồn) theo thứ tự bất kỳ."""
        raise NotImplementedError


class Store:
    """Có sẵn. Kho: sổ tồn đang dùng."""

    def __init__(self, stock):
        self.stock = stock


def make_store(cls=StockV1):
    """Có sẵn. Kho mẫu: 6 mã."""
    stock = cls()
    for sku, qty in (("AT-BASIC-M", 120), ("AT-BASIC-L", 80), ("QJ-SHORT-M", 45), ("TAT-COTTON", 300), ("AK-GIO-XL", 12), ("QL-JOG-L", 0)):
        stock.add(sku, qty)
    return Store(stock)


def parse(text):
    """(SKU in hoa, số lượng) từ "SKU xSỐ"; SKU 3 đến 15 ký tự chữ, số, gạch ngang; số lượng 1 đến 10000."""
    raise NotImplementedError


def switch(store, cls):
    """Đổi giải pháp, giữ nguyên mọi mã và tồn."""
    raise NotImplementedError


def workload(cls, n):
    """Có sẵn. Nhập n mã, rồi n lần xuất kho và n lần tra."""
    s = cls()
    for i in range(n):
        s.add("SKU%06d" % i, 5)
    for i in range(n):
        s.take("SKU%06d" % ((i * 7919) % n), 1)
        s.qty("SKU%06d" % ((i * 104729) % n))


def benchmark(sizes):
    """Mỗi n: (n, ms giải pháp 1, ms giải pháp 2) của workload."""
    raise NotImplementedError
