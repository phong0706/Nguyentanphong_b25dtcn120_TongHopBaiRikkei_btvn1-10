from bao_gia import PricingService, QuoteCache


def make():
    service = PricingService()
    return service, QuoteCache(service)


def test_loai_xe_khac_gia_khac():
    service, cache = make()
    assert cache.quote(5.2, "Bike") == 35400
    assert cache.quote(5.2, "Car") == 90700


def test_lam_tron_01_km():
    service, cache = make()
    assert cache.quote(5.8, "Bike") == 37900
    assert cache.quote(5.24, "Bike") == 35400 and service.calls == 2


def test_goi_lai_khong_goi_dich_vu():
    service, cache = make()
    for _ in range(500):
        cache.quote(3.0, "Car")
        cache.quote(3.0, "Bike")
    assert service.calls == 2 and cache.size() == 2


def test_reset_xoa_gia_cu():
    service, cache = make()
    cache.quote(5.2, "Car")
    service.surge = 1.5
    cache.reset()
    assert cache.size() == 0
    assert cache.quote(5.2, "Car") == 136100 and service.calls == 2
