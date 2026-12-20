"""Bộ nhớ đệm báo giá có giới hạn kích thước cho máy chủ báo giá Xanh SM."""


class PricingService:
    """Có sẵn. Mô phỏng dịch vụ tính giá; đếm số lần bị gọi."""

    BASE = {"Bike": 13000, "Car": 20000}
    PER_KM = {"Bike": 4300, "Car": 13600}

    def __init__(self):
        self.calls = 0

    def price(self, distance_km, vehicle):
        """Có sẵn. Cước (đồng, làm tròn tới 100)."""
        self.calls += 1
        raw = self.BASE[vehicle] + self.PER_KM[vehicle] * distance_km
        return int(round(raw / 100)) * 100


class LimitedQuoteCache:
    def __init__(self, service, max_items):
        # Kiểm tra max_items; tự chọn các thuộc tính lưu giá và số liệu thống kê.
        self._service = service
        raise NotImplementedError

    def quote(self, distance_km, vehicle):
        """Giá cho (quãng đường làm tròn 0,1 km, loại xe); lưu tối đa max_items giá, bỏ giá lâu nhất chưa dùng."""
        raise NotImplementedError

    def keys(self):
        """Các khóa đang lưu, từ lâu nhất chưa dùng tới vừa dùng."""
        raise NotImplementedError

    def stats_line(self):
        """Dòng thống kê cho màn hình theo dõi."""
        raise NotImplementedError


if __name__ == "__main__":
    service = PricingService()
    cache = LimitedQuoteCache(service, 2)
    print(cache.quote(5.2, "Bike"), cache.quote(5.2, "Car"), cache.quote(5.24, "Bike"))
    print(cache.quote(12.0, "Car"), cache.keys())
    print(cache.quote(5.2, "Car"), cache.keys())
    print(cache.stats_line(), "| gọi dịch vụ:", service.calls)
    for bad in ((3.0, "Truck"), (0, "Bike")):
        try:
            cache.quote(*bad)
        except ValueError as error:
            print("Từ chối:", error)
