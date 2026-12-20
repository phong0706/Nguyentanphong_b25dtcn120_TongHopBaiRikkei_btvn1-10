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



from ma_khuyen_mai import clean_codes, new_codes


def test_giu_thu_tu():
    assert clean_codes(["XANH50", "GIAM20", "SANBAY", "DEMMUA"]) == ["XANH50", "GIAM20", "SANBAY", "DEMMUA"]


def test_bo_trung_khong_phan_biet_hoa_thuong():
    assert clean_codes(["GIAM20", "giam20 ", " Giam20"]) == ["GIAM20"]


def test_bo_ma_rong():
    assert clean_codes(["", "   ", "XANH50"]) == ["XANH50"]
    assert clean_codes([]) == []


def test_ma_moi():
    assert new_codes(["GIAM20", "sanbay"], ["SANBAY", "DEMMUA", "giam20", "DEMMUA", "MUAXUAN"]) == ["DEMMUA", "MUAXUAN"]
    assert new_codes([], ["a", "B"]) == ["A", "B"]


def test_dot_lon():
    old = ["M%06d" % i for i in range(60000)]
    incoming = ["M%06d" % i for i in range(30000, 90000)]
    result = run_limited(lambda: new_codes(old, incoming), 2, "60.000 mã cũ, 60.000 mã mới phải xong trong 2 giây")
    assert len(result) == 30000 and result[0] == "M060000"
