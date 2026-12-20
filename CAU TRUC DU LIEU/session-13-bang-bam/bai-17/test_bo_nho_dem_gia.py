import threading as _threading

_threading.stack_size(64 * 1024 * 1024)


def run_limited(task, seconds, message):
    """Chạy task tối đa seconds giây; quá giờ thì test thất bại với lời nhắn message."""
    box, errors = [], []

    def target():
        try:
            box.append(task())
        except BaseException as error:
            errors.append(error)

    worker = _threading.Thread(target=target, daemon=True)
    worker.start()
    worker.join(seconds)
    if errors:
        raise errors[0]
    assert box, message
    return box[0]



import pytest
from bo_nho_dem_gia import PricingService, LimitedQuoteCache


def make(n):
    service = PricingService()
    return service, LimitedQuoteCache(service, n)


def test_dung_lai_gia():
    service, cache = make(3)
    assert cache.quote(5.2, "Bike") == 35400 and cache.quote(5.24, "Bike") == 35400
    assert service.calls == 1


def test_loai_gia_lau_nhat_chua_dung():
    service, cache = make(2)
    cache.quote(5.2, "Bike")
    cache.quote(5.2, "Car")
    cache.quote(5.2, "Bike")
    cache.quote(12.0, "Car")
    assert cache.keys() == [(5.2, "Bike"), (12.0, "Car")]


def test_thong_ke():
    service, cache = make(2)
    for args in ((1.0, "Bike"), (1.0, "Bike"), (2.0, "Bike"), (3.0, "Bike"), (1.0, "Bike")):
        cache.quote(*args)
    assert cache.stats_line() == "Trúng 1 / Trượt 4 / Loại 2 / Đang lưu 2"


def test_tu_choi():
    with pytest.raises(ValueError, match="Kích thước bộ nhớ đệm phải từ 1 trở lên"):
        LimitedQuoteCache(PricingService(), 0)
    service, cache = make(1)
    with pytest.raises(ValueError, match="Loại xe không hợp lệ: Truck"):
        cache.quote(3.0, "Truck")
    with pytest.raises(ValueError, match="Quãng đường không hợp lệ"):
        cache.quote(-1, "Bike")
    assert cache.stats_line() == "Trúng 0 / Trượt 0 / Loại 0 / Đang lưu 0"


def test_kich_thuoc_1():
    service, cache = make(1)
    cache.quote(1.0, "Bike")
    cache.quote(2.0, "Bike")
    assert cache.keys() == [(2.0, "Bike")]


def test_nhieu_yeu_cau():
    def work():
        service, cache = make(1000)
        for i in range(200000):
            cache.quote(1 + (i * 7919) % 3000 / 10, "Car" if i % 3 else "Bike")
        return service, cache
    service, cache = run_limited(work, 3, "200.000 yêu cầu phải xong trong 3 giây")
    assert len(cache.keys()) == 1000 and service.calls + int(cache.stats_line().split()[1]) == 200000
