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



import random
from diem_danh_gia import averages_v1, averages_v2, warning_lines

R = [("TX1001", 5), ("TX1002", 3), ("tx1001 ", 4), ("TX1003", 4), ("TX1002", 4), ("TX1002", 3),
     ("TX1003", 6), ("TX1003", 3), ("TX1002", 0), ("TX1009", 5), ("TX1003", 4), ("TX1001", 5)]
D = ["TX1001", "TX1002", "TX1003", "TX1004"]


def test_vi_du():
    for f in (averages_v1, averages_v2):
        assert f(R, D) == {"TX1001": (4.67, 3), "TX1002": (3.33, 3), "TX1003": (3.67, 3), "TX1004": (None, 0)}


def test_bo_sao_sai():
    for f in (averages_v1, averages_v2):
        assert f([("A", 0), ("A", 6), ("A", 4.5), ("A", "5"), ("A", 2)], ["A"]) == {"A": (2.0, 1)}


def test_tai_xe_ngoai_danh_sach_va_rong():
    for f in (averages_v1, averages_v2):
        assert f(R, []) == {} and f([], ["TX1"]) == {"TX1": (None, 0)}


def test_hai_giai_phap_cung_ket_qua():
    rng = random.Random(16)
    for _ in range(200):
        ratings = [(rng.choice(["a", "B ", "c", "d"]), rng.randint(0, 6)) for _ in range(rng.randint(0, 20))]
        drivers = rng.sample(["A", "B", "C", "E"], rng.randint(0, 4))
        assert averages_v1(ratings, drivers) == averages_v2(ratings, drivers)


def test_canh_bao():
    assert warning_lines(R, D, 3.8) == ["TX1002: 3.33 sao (3 đánh giá) - cần nhắc nhở",
                                       "TX1003: 3.67 sao (3 đánh giá) - cần nhắc nhở"]
    assert warning_lines(R, D, 3.0) == ["Không có tài xế cần nhắc nhở"]


def test_du_lieu_lon():
    ratings = [("TX%05d" % (i % 20000), 1 + i % 5) for i in range(200000)]
    drivers = ["TX%05d" % i for i in range(20000)]
    result = run_limited(lambda: warning_lines(ratings, drivers, 3.5), 2, "200.000 đánh giá, 20.000 tài xế phải xong trong 2 giây")
    assert len(result) == 12000 and result[0] == "TX00000: 1.0 sao (10 đánh giá) - cần nhắc nhở"
