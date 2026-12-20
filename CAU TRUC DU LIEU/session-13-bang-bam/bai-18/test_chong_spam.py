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
from chong_spam import RateLimiter, blocked_report

REQ = [("KH01", 0), ("KH01", 10), ("KH02", 15), ("kh01 ", 20), ("KH01", 30), ("KH01", 59),
       ("KH01", 60), ("KH02", 61), ("KH01", 61), ("KH01", 70)]


def test_vi_du():
    r = RateLimiter(3, 60)
    assert [r.allow(c, t) for c, t in REQ] == [True, True, True, True, False, False, True, True, False, True]


def test_bien_khung_thoi_gian():
    r = RateLimiter(1, 60)
    assert r.allow("A", 0) and not r.allow("A", 59) and r.allow("A", 60)


def test_bi_chan_khong_chiem_cho():
    r = RateLimiter(2, 10)
    assert [r.allow("A", t) for t in (0, 1, 2, 3, 4, 10, 11, 12)] == [True, True, False, False, False, True, True, False]


def test_tham_so_va_thoi_gian():
    for bad in ((0, 60), (3, 0)):
        with pytest.raises(ValueError, match="Giới hạn và khung thời gian phải từ 1 trở lên"):
            RateLimiter(*bad)
    r = RateLimiter(3, 60)
    r.allow("A", 5)
    with pytest.raises(ValueError, match="Thời gian không tăng dần"):
        r.allow("B", 4)


def test_bao_cao():
    assert blocked_report(REQ, 3, 60) == ["KH01: chặn 3 yêu cầu"]
    assert blocked_report([], 3, 60) == ["Không có khách bị chặn"]


def test_200000_yeu_cau():
    data = [("KH%05d" % (i % 1000), i // 100) for i in range(200000)]
    lines = run_limited(lambda: blocked_report(data, 5, 60), 2, "200.000 yêu cầu phải xong trong 2 giây")
    assert len(lines) == 1000 and lines[0] == "KH00000: chặn 33 yêu cầu"
