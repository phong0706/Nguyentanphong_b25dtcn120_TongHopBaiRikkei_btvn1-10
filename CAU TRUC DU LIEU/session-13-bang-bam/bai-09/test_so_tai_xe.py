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



from so_tai_xe import DriverRegistry


def test_dang_ky_va_tra_cuu():
    r = DriverRegistry()
    assert r.register("TX1001", "An") == "Đã đăng ký TX1001: An"
    assert r.lookup("TX1001") == "TX1001 | An | Nghỉ"
    assert r.lookup("TX7777") == "Không có tài xế TX7777"


def test_chuan_hoa_ma():
    r = DriverRegistry()
    assert r.register(" tx1002 ", "Bình") == "Đã đăng ký TX1002: Bình"
    assert r.lookup("Tx1002") == "TX1002 | Bình | Nghỉ"


def test_ma_trung_va_ma_sai():
    r = DriverRegistry()
    r.register("TX1001", "An")
    assert r.register("tx1001", "Cường") == "Mã đã tồn tại: TX1001"
    for bad in ("", "TX", "TX123", "TX123456", "TX12a4", "AB1234"):
        assert r.register(bad, "X") == "Mã không hợp lệ: " + bad.strip().upper()


def test_trang_thai_va_bo_dem():
    r = DriverRegistry()
    r.register("TX1001", "An")
    r.register("TX1002", "Bình")
    assert r.set_status("TX1001", "Sẵn sàng") == "TX1001: Sẵn sàng"
    r.set_status("TX1001", "Sẵn sàng")
    r.set_status("TX1002", "Sẵn sàng")
    r.set_status("TX1002", "Đang chở khách")
    assert r.count_available() == 1
    assert r.set_status("TX9999", "Nghỉ") == "Không có tài xế TX9999"
    assert r.set_status("TX1001", "Bay") == "Trạng thái không hợp lệ: Bay"
    assert r.count_available() == 1


def test_trang_thai_sai_kiem_truoc():
    r = DriverRegistry()
    assert r.set_status("TX9999", "Bay") == "Trạng thái không hợp lệ: Bay"


def test_100000_tai_xe():
    def work():
        r = DriverRegistry()
        for i in range(100000):
            r.register("TX%05d" % i, "Tài xế")
            if i % 2:
                r.set_status("TX%05d" % i, "Sẵn sàng")
        total = 0
        for i in range(100000):
            total += r.count_available()
        return r, total
    r, total = run_limited(work, 3, "100.000 tài xế phải xử lý xong trong 3 giây")
    assert r.count_available() == 50000 and total == 50000 * 100000
    assert r.lookup("TX54321") == "TX54321 | Tài xế | Sẵn sàng"
