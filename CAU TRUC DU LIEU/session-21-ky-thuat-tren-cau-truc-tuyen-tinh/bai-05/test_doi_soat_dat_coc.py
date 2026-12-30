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
from doi_soat_dat_coc import find_two_deposits, report

AMOUNTS = [900, 350, 1250, 600, 350, 800]


def test_kich_ban_cua_de():
    assert report(AMOUNTS, 1500) == "Chuyển khoản 1500: đơn 0 và 3 (900 + 600), xét 4 khoản"
    assert report(AMOUNTS, 1600) == "Chuyển khoản 1600: đơn 1 và 2 (350 + 1250), xét 3 khoản"
    assert report(AMOUNTS, 700) == "Chuyển khoản 700: đơn 1 và 4 (350 + 350), xét 5 khoản"
    assert report(AMOUNTS, 1800) == "Chuyển khoản 1800: không khớp hai đơn nào, xét 6 khoản"


def test_rong_va_mot_khoan():
    assert find_two_deposits([], 1500) == (None, 0)
    assert find_two_deposits([900], 1800) == (None, 1)
    assert find_two_deposits([900, 900], 1800) == ((0, 1), 2)


def test_khong_ghep_mot_don_voi_chinh_no():
    for amount in AMOUNTS:
        orders, steps = find_two_deposits(AMOUNTS, 2 * amount)
        assert orders is None or orders[0] < orders[1]


def test_doi_chieu_vet_can_tren_500_bo_nho():
    rng = random.Random(21)
    for _ in range(500):
        a = [rng.randint(1, 30) * 50 for _ in range(rng.randint(0, 9))]
        x = rng.randint(2, 60) * 50
        co = any(a[i] + a[j] == x for i in range(len(a)) for j in range(i + 1, len(a)))
        orders, steps = find_two_deposits(a, x)
        if orders is None:
            assert not co and steps == len(a)
        else:
            assert 0 <= orders[0] < orders[1] < len(a) and a[orders[0]] + a[orders[1]] == x


def test_60000_khoan_trong_2_giay():
    amounts = list(range(1, 60001))
    result = run_limited(lambda: find_two_deposits(amounts, 10 ** 9), 2, "quá 2 giây: tra trong list phải dò từng phần tử, hãy dùng từ điển")
    assert result == (None, 60000)
