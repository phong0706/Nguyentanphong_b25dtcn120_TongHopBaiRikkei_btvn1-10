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
from combo_voucher import find_combo_brute, find_combo_hash, suggest, suggest_all

SERVICES = [("Đưa đón sân bay", 150), ("Bữa tối", 320), ("Spa", 480), ("Thuê xe máy", 0),
            ("Tour nửa ngày", 250), ("Bữa tối trên du thuyền", 600), ("Massage chân", 410), ("Tour đêm", 250)]
PRICES = [150, 320, 480, 0, 250, 600, 410, 250]


def test_kich_ban_cua_de():
    assert suggest_all(SERVICES, [730, 500, 960, 150, 1080]) == [
        "Voucher 730: Spa + Tour nửa ngày (480 + 250)", "Voucher 500: Tour nửa ngày + Tour đêm (250 + 250)",
        "Voucher 960: chưa có combo phù hợp", "Voucher 150: chưa có combo phù hợp",
        "Voucher 1080: Spa + Bữa tối trên du thuyền (480 + 600)", "Có combo: 3/5 voucher"]


def test_rong_va_mot_dich_vu():
    assert suggest_all([], [500]) == ["Voucher 500: chưa có combo phù hợp", "Có combo: 0/1 voucher"]
    assert find_combo_hash([480], 960) is None and find_combo_brute([480], 960) is None
    assert suggest_all(SERVICES, []) == ["Có combo: 0/0 voucher"]


def test_hai_dich_vu_cung_gia():
    assert find_combo_hash([250, 250], 500) == (0, 1)
    assert find_combo_hash([250, 100, 250, 250], 500) == (0, 2)
    assert find_combo_brute([250, 100, 250, 250], 500) == (0, 2)


def test_dich_vu_chua_co_gia_bi_bo_qua():
    assert find_combo_hash(PRICES, 150) is None, "không ghép dịch vụ 150 với dịch vụ giá 0"
    assert find_combo_brute(PRICES, 150) is None
    assert find_combo_hash([0, 0], 0) is None and find_combo_brute([0, 0], 0) is None
    assert find_combo_hash([-50, 300, 250], 250) is None


def test_hai_ham_cung_hop_le_tren_400_bo_nho():
    rng = random.Random(21)
    for _ in range(400):
        prices = [rng.choice([0, 0, 50, 100, 150, 200, 250, 300, 350, -100]) for _ in range(rng.randint(0, 9))]
        voucher = rng.choice([100, 200, 300, 400, 500, 600, 0])
        a, b = find_combo_brute(prices, voucher), find_combo_hash(prices, voucher)
        assert (a is None) == (b is None), (prices, voucher, a, b)
        if b is not None:
            i, j = b
            assert 0 <= i < j < len(prices) and prices[i] > 0 and prices[j] > 0 and prices[i] + prices[j] == voucher


def test_100000_dich_vu_30_voucher_trong_2_giay():
    services = [("DV%d" % k, k + 1) for k in range(100000)]
    lines = run_limited(lambda: suggest_all(services, [10 ** 9] * 29 + [199999]), 2, "quá 2 giây: mỗi voucher chỉ được duyệt danh sách một lượt")
    assert lines[-2] == "Voucher 199999: DV99998 + DV99999 (99999 + 100000)" and lines[-1] == "Có combo: 1/30 voucher"
