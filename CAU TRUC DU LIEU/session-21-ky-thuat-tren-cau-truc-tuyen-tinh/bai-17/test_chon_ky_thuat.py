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
from chon_ky_thuat import find_brute, find_two_pointers, find_sorted_copy, find_hash, choose, solve


def hop_le(prices, voucher, result):
    if find_brute(prices, voucher) is None:
        return result is None
    return result is not None and 0 <= result[0] < result[1] < len(prices) and prices[result[0]] + prices[result[1]] == voucher


def test_kich_ban_cua_de():
    small = [150, 320, 480, 250, 600, 410]
    assert solve(small, 730) == ("vét cạn", (1, 5)) and solve(small, 960) == ("vét cạn", None)
    big = [50 + 7 * k for k in range(40)]
    assert solve(big, 408, already_sorted=True) == ("hai con trỏ", (5, 39))
    assert solve(big, 407, already_sorted=True) == ("hai con trỏ", None)


def test_bang_quyet_dinh():
    assert choose(20, True, True) == "vét cạn" and choose(0, False, False) == "vét cạn"
    assert choose(21, True, False) == "hai con trỏ" and choose(21, True, True) == "hai con trỏ"
    assert choose(21, False, True) == "xếp rồi hai con trỏ"
    assert choose(21, False, False) == "bảng băm" and choose(10 ** 6, False, False) == "bảng băm"


def test_xep_ban_sao_tra_vi_tri_goc_va_khong_doi_list():
    prices = [600, 150, 480, 150, 320]
    assert find_sorted_copy(prices, 300) == (1, 3)
    assert find_sorted_copy(prices, 920) == (0, 4)
    assert find_sorted_copy(prices, 1200) is None, "không ghép giá 600 với chính nó"
    assert prices == [600, 150, 480, 150, 320]


def test_bon_ham_hop_le_tren_500_bo_nho():
    rng = random.Random(21)
    for _ in range(500):
        prices = [rng.randint(1, 20) * 50 for _ in range(rng.randint(0, 9))]
        voucher = rng.randint(2, 40) * 50
        assert hop_le(prices, voucher, find_hash(prices, voucher)), (prices, voucher)
        assert hop_le(prices, voucher, find_sorted_copy(prices, voucher)), (prices, voucher)
        ordered = sorted(prices)
        assert hop_le(ordered, voucher, find_two_pointers(ordered, voucher)), (ordered, voucher)


def test_solve_chay_dung_ham_duoc_chon():
    mixed = [50 + 7 * ((k * 17) % 40) for k in range(40)]
    for kwargs, name in [({}, "bảng băm"), ({"memory_tight": True}, "xếp rồi hai con trỏ")]:
        got_name, result = solve(mixed, 408, **kwargs)
        assert got_name == name and result is not None and hop_le(mixed, 408, result)
        assert solve(mixed, 407, **kwargs) == (name, None)
    assert solve([], 100) == ("vét cạn", None)


def test_200000_gia_trong_2_giay():
    prices = [((k * 7919) % 200003) + 1 for k in range(200000)]
    assert run_limited(lambda: find_hash(prices, 10 ** 9), 2, "quá 2 giây") is None
    assert run_limited(lambda: find_sorted_copy(prices, 10 ** 9), 2, "quá 2 giây") is None
    ordered = sorted(prices)
    assert run_limited(lambda: find_two_pointers(ordered, 10 ** 9), 2, "quá 2 giây") is None
