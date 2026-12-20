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



from dem_chuyen import count_trips, drivers_reaching


def test_dem_dung():
    assert count_trips(["TX1001", "TX1002", "TX1001"]) == {"TX1001": 2, "TX1002": 1}


def test_lan_dau_la_mot():
    assert count_trips(["TX1003"]) == {"TX1003": 1}
    assert count_trips([]) == {}


def test_chuan_hoa_ma():
    counts = count_trips(["TX1001", "tx1001 ", " Tx1001"])
    assert counts == {"TX1001": 3}


def test_thu_tu_va_dat_thuong():
    counts = count_trips(["TX1002", "TX1001", "TX1002", "TX1003", "TX1001"])
    assert list(counts) == ["TX1002", "TX1001", "TX1003"]
    assert drivers_reaching(counts, 2) == ["TX1002", "TX1001"]
    assert drivers_reaching(counts, 3) == []


def test_nhat_ky_lon():
    log = ["TX%05d" % (i % 40000) for i in range(200000)]
    counts = run_limited(lambda: count_trips(log), 2, "200.000 dòng nhật ký phải đếm xong trong 2 giây")
    assert len(counts) == 40000 and counts["TX39999"] == 5
