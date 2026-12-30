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
from luot_tim_kiem import window_sums, moving_average, average_line

COUNTS = [40, 55, 70, 120, 90, 60, 30, 85]


def test_kich_ban_cua_de():
    assert average_line(COUNTS, 3) == "TB 3 giờ: 55.0 81.7 93.3 90.0 60.0 58.3"
    assert average_line(COUNTS, 1) == "TB 1 giờ: 40.0 55.0 70.0 120.0 90.0 60.0 30.0 85.0"
    assert average_line(COUNTS, 8) == "TB 8 giờ: 68.8"
    assert average_line(COUNTS, 9) == "TB 9 giờ: (không đủ dữ liệu)"


def test_tong_cua_so():
    assert window_sums(COUNTS, 3) == [165, 245, 280, 270, 180, 175]
    assert window_sums(COUNTS, 8) == [550]
    assert window_sums(COUNTS, 7) == [465, 510]


def test_k_lon_hon_do_dai_va_day_rong():
    assert window_sums(COUNTS, 9) == []
    assert window_sums([], 1) == []
    assert moving_average([], 3) == []


def test_k_khong_hop_le():
    for k in (0, -3):
        try:
            window_sums(COUNTS, k)
        except ValueError as error:
            assert str(error) == "k phải lớn hơn 0"
        else:
            assert False, "k <= 0 phải báo ValueError"


def test_doi_chieu_cach_tinh_lai():
    rng = random.Random(21)
    for _ in range(300):
        a = [rng.randint(0, 200) for _ in range(rng.randint(0, 30))]
        k = rng.randint(1, 32)
        assert window_sums(a, k) == [sum(a[i:i + k]) for i in range(len(a) - k + 1)]


def test_200000_gio_trong_2_giay():
    a = [k % 97 for k in range(200000)]
    result = run_limited(lambda: window_sums(a, 50000), 2, "quá 2 giây: không tính lại tổng của cả cửa sổ ở mỗi bước")
    assert len(result) == 150001 and result[0] == sum(a[:50000]) and result[-1] == sum(a[150000:])
