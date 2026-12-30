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
from gia_thay_doi import build_prefix, range_sum, update_price, answer_requests, answer_requests_brute

PRICES = [850, 850, 920, 1100, 1250, 1250, 900]


def test_kich_ban_cua_de():
    prefix = build_prefix(PRICES)
    assert prefix == [0, 850, 1700, 2620, 3720, 4970, 6220, 7120]
    assert range_sum(prefix, 2, 4) == 3270 and range_sum(prefix, 0, 6) == 7120
    requests = [("sum", 2, 4), ("set", 3, 1300), ("sum", 2, 4), ("set", 6, 950), ("sum", 0, 6), ("set", 0, 850), ("set", 9, 500), ("sum", 6, 6)]
    assert answer_requests(PRICES, requests) == ([3270, 4, 3470, 1, 7370, 0, 0, 950], 5)


def test_khoang_khong_hop_le():
    prefix = build_prefix(PRICES)
    assert range_sum(prefix, 5, 3) is None and range_sum(prefix, -1, 2) is None and range_sum(prefix, 4, 7) is None
    assert range_sum(prefix, 6, 6) == 900 and range_sum(build_prefix([]), 0, 0) is None


def test_cap_nhat_sua_tai_cho_dung_so_o():
    prices = list(PRICES)
    prefix = build_prefix(prices)
    same = prefix
    assert update_price(prices, prefix, 3, 1300) == 4
    assert prefix is same and prefix == build_prefix(prices) and prices[3] == 1300
    assert update_price(prices, prefix, 6, 950) == 1 and update_price(prices, prefix, 0, 800) == 7
    assert prefix == build_prefix(prices)


def test_cap_nhat_khong_hop_le_khong_doi_gi():
    prices = list(PRICES)
    prefix = build_prefix(prices)
    for night, price in [(-1, 500), (7, 500), (2, 0), (2, -100), (2, 920)]:
        assert update_price(prices, prefix, night, price) == 0
    assert prices == PRICES and prefix == build_prefix(PRICES)


def test_khong_doi_list_goc_va_yeu_cau_la():
    prices = list(PRICES)
    results, touched = answer_requests(prices, [("set", 1, 999), ("sum", 0, 1), ("xoa", 1, 1)])
    assert results == [6, 1849, None] and touched == 6 and prices == PRICES


def test_khop_ban_doi_chieu_tren_300_bo_ngau_nhien():
    rng = random.Random(21)
    for _ in range(300):
        prices = [rng.randint(5, 30) * 50 for _ in range(rng.randint(0, 9))]
        requests = []
        for _ in range(rng.randint(0, 12)):
            if rng.random() < 0.6:
                requests.append(("sum", rng.randint(-1, 9), rng.randint(-1, 9)))
            else:
                requests.append(("set", rng.randint(-1, 9), rng.randint(-1, 30) * 50))
        got, touched = answer_requests(prices, requests)
        want = answer_requests_brute(prices, requests)
        for request, g, w in zip(requests, got, want):
            if request[0] == "sum":
                assert g == w, (prices, requests)
            else:
                assert (g > 0) == (w == 1), (prices, requests)


def test_200000_dem_va_200000_cau_hoi_trong_2_giay():
    prices = [500 + (k % 97) * 10 for k in range(200000)]
    requests = [("sum", k % 1000, 199999 - (k % 1000)) for k in range(200000)]
    results, touched = run_limited(lambda: answer_requests(prices, requests), 2, "quá 2 giây: mỗi câu hỏi tổng phải là một phép trừ")
    assert touched == 0 and results[0] == sum(prices) and len(results) == 200000
