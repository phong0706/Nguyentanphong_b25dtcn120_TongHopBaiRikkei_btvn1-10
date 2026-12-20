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



from doi_soat import reconcile, report

TRIPS = ["CX0001", "CX0002", "cx0003 ", "CX0004", "CX0002", "CX0005"]
PAYMENTS = [("CX0001", 125000), ("CX0003", 48000), ("CX0009", 61000), ("cx0001", 125000),
            ("CX0005", 230000), ("CX0001", 125000), ("CX0009", 61000)]


def test_ba_danh_sach():
    result = reconcile(TRIPS, PAYMENTS)
    assert result["chua_thanh_toan"] == ["CX0002", "CX0004"]
    assert result["khong_co_chuyen"] == ["CX0009"]
    assert result["thanh_toan_trung"] == ["CX0001", "CX0009"]


def test_chuyen_lap_lai_tinh_mot():
    result = reconcile(["CX1", "CX1", "CX1"], [])
    assert result["chua_thanh_toan"] == ["CX1"]


def test_rong():
    assert reconcile([], []) == {"chua_thanh_toan": [], "khong_co_chuyen": [], "thanh_toan_trung": []}
    assert reconcile([], [("CX7", 1)])["khong_co_chuyen"] == ["CX7"]


def test_bao_cao():
    assert report(reconcile(TRIPS, PAYMENTS)) == [
        "Chưa thanh toán (2): CX0002, CX0004",
        "Thanh toán không có chuyến (1): CX0009",
        "Thanh toán trùng (2): CX0001, CX0009"]
    assert report(reconcile(["A"], [("a", 1)]))[0] == "Chưa thanh toán (0): không có"


def test_ngay_lon():
    trips = ["CX%06d" % i for i in range(200000)]
    payments = [("CX%06d" % i, 50000) for i in range(1000, 201000)]
    result = run_limited(lambda: reconcile(trips, payments), 2, "200.000 chuyến và 200.000 thanh toán phải xong trong 2 giây")
    assert len(result["chua_thanh_toan"]) == 1000 and result["chua_thanh_toan"][0] == "CX000000"
    assert len(result["khong_co_chuyen"]) == 1000 and result["thanh_toan_trung"] == []
