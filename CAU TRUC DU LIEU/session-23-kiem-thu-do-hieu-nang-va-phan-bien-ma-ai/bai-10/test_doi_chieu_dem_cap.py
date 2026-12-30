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
import pytest
from doi_chieu_dem_cap import compare, count_pairs_brute, count_pairs_fast, count_pairs_v1, make_cases, random_case, summary


@pytest.mark.parametrize("amounts, target, expected", [
    ([], 100, 0),
    ([50], 100, 0),
    ([50, 50], 100, 1),
    ([50, 30, 50, 20, 50], 100, 3),
    ([30, 70, 30, 70], 100, 4),
    ([10, 20, 30], 99, 0),
    ([0, 0, 0, 0], 0, 6),
    ([40, 60, 40], 101, 0),
])
def test_hai_ham_dem_cap(amounts, target, expected):
    before = list(amounts)
    assert count_pairs_brute(amounts, target) == expected
    assert count_pairs_fast(amounts, target) == expected
    assert amounts == before, "không được sửa danh sách hóa đơn"


def test_random_case_dung_dac_ta():
    rng = random.Random(5)
    sizes, targets, values = set(), set(), set()
    for _ in range(400):
        amounts, target = random_case(rng)
        sizes.add(len(amounts))
        targets.add(target)
        values.update(amounts)
        assert all(0 <= amount <= 5 for amount in amounts) and 0 <= target <= 10
    assert sizes == set(range(8)) and targets == set(range(11)) and values == set(range(6))


def test_kich_ban_va_hat_giong():
    assert make_cases(23, 2) == [([0, 0, 4, 2], 6), ([4, 2, 1, 5, 1, 2], 7)]
    assert make_cases(23, 60) == make_cases(23, 60)
    assert make_cases(23, 60) != make_cases(24, 60)
    random.seed(4)
    first = make_cases(9, 5)
    random.seed(77)
    assert make_cases(9, 5) == first


def test_compare():
    cases = [([1], 2), ([1, 1], 2), ([2, 2, 2], 4)]
    assert compare(count_pairs_v1, count_pairs_brute, cases) == (1, ([1], 2))
    assert compare(count_pairs_fast, count_pairs_brute, cases) is None
    assert compare(count_pairs_v1, count_pairs_brute, [([1], 3), ([3, 3], 6)]) == (2, ([3, 3], 6))
    assert compare(count_pairs_v1, count_pairs_brute, []) is None


def test_compare_truyen_ban_sao():
    def eat(amounts, target):
        amounts.clear()
        return 0

    cases = [([7, 8], 99)]
    assert compare(eat, count_pairs_brute, cases) is None
    assert cases == [([7, 8], 99)]


def test_summary():
    assert summary(count_pairs_fast, count_pairs_brute, 23, 200) == "hạt giống 23, 200 bộ: khớp cả"
    line = summary(count_pairs_v1, count_pairs_brute, 23, 200)
    cases = make_cases(23, 200)
    wrong = [k for k, (a, t) in enumerate(cases, 1) if count_pairs_v1(list(a), t) != count_pairs_brute(a, t)]
    a, t = cases[wrong[0] - 1]
    assert line == f"hạt giống 23, 200 bộ: sai {len(wrong)} bộ, đầu tiên là bộ số {wrong[0]}: {(a, t)}, hàm nhanh trả {count_pairs_v1(list(a), t)}, vét cạn trả {count_pairs_brute(a, t)}"


def test_500_bo_ngau_nhien_khop_vet_can():
    for amounts, target in make_cases(301, 500):
        assert count_pairs_fast(list(amounts), target) == count_pairs_brute(amounts, target)


def test_200_nghin_hoa_don_trong_2_giay():
    rng = random.Random(1)
    amounts = [rng.randint(1, 500) for _ in range(200_000)]
    result = run_limited(lambda: count_pairs_fast(amounts, 500), 2, "count_pairs_fast quá 2 giây với 200.000 hóa đơn")
    assert result > 0
