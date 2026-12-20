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



from tra_bien_so import PlateIndex


def build():
    index = PlateIndex()
    for raw, vehicle in [("30A-123.45", "XE1001"), ("51F-888.12", "XE1002"), ("30A 12346", "XE1003"),
                         ("29D-555.10", "XE1005")]:
        index.add(raw, vehicle)
    return index


def test_ghi_va_tra():
    index = build()
    assert index.find("30a12345") == "XE1001" and index.find("30A-123.4") is None


def test_ghi_sai_va_trung():
    index = build()
    assert index.add("30a12345", "XE1009") == "Biển số đã có: 30A12345 (XE1001)"
    for bad in ("3OA-111.11", "30A-12", "30-12345", "30AB12345", "30A1234567", ""):
        assert index.add(bad, "X").startswith("Biển số không hợp lệ")
    assert index.add("30A-1234", "XE2000") == "Đã ghi 30A1234 -> XE2000"


def test_gan_dung_mot_ky_tu():
    index = build()
    assert index.find_similar("51F-BB8.12") == []
    assert index.find_similar("51F-8B8.12") == ["51F88812"]
    assert index.find_similar("29D-555.I0") == ["29D55510"]


def test_nham_chu_cai_seri_va_khong_thuoc_cap():
    index = build()
    assert index.find_similar("290-555.10") == ["29D55510"]
    assert index.find_similar("30A-123.47") == [] and index.find_similar("30A12345") == []
    assert index.gate_message("29O-555.10") == "Không có xe: 29O55510"


def test_cong():
    index = build()
    assert index.gate_message("30A12345") == "Mở cổng: 30A12345 (XE1001)"
    assert index.gate_message("30A-I23.45") == "Kiểm tra lại: 30AI2345 có thể là 30A12345 (XE1001)"
    assert index.gate_message("290-555.10") == "Kiểm tra lại: 29055510 có thể là 29D55510 (XE1005)"
    assert index.gate_message("51F-BB8.12") == "Không có xe: 51FBB812"


def test_100000_bien():
    def work():
        index = PlateIndex()
        for i in range(100000):
            index.add("%02dA%05d" % (i % 90 + 10, i), "XE%06d" % i)
        return [index.gate_message("%02dA%05d" % (i % 90 + 10, i)) for i in range(0, 100000, 2)] + \
               [index.find_similar("%02dA%05d" % (i % 90 + 10, i)) for i in range(1, 100000, 2)]
    out = run_limited(work, 3, "100.000 biển số phải xong trong 3 giây")
    assert out[0] == "Mở cổng: 10A00000 (XE000000)" and len(out) == 100000
