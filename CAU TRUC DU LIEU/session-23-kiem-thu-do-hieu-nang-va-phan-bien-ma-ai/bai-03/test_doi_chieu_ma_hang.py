import random
from doi_chieu_ma_hang import compare, count_failures, unique_brute, unique_fast, unique_fixed


def cases6():
    return [[], [5], [3, 3, 3], [1, 2, 4], [4, 1, 4, 2], [2, 1]]


def test_kich_ban_cua_de():
    cases = cases6()
    assert compare(unique_fast, unique_brute, cases) == (5, [4, 1, 4, 2])
    assert count_failures(unique_fast, unique_brute, cases) == 2
    assert compare(unique_fixed, unique_brute, cases) is None
    assert count_failures(unique_fixed, unique_brute, cases) == 0


def test_du_lieu_goc_khong_bi_sua():
    cases = cases6()
    compare(unique_fast, unique_brute, cases)
    count_failures(unique_fast, unique_brute, cases)
    assert cases == cases6(), "compare và count_failures không được làm đổi các bộ dữ liệu"


def test_danh_so_tu_1():
    assert compare(unique_fast, unique_brute, [[2, 1]]) == (1, [2, 1])
    assert compare(unique_fast, unique_brute, [[1], [1, 2], [3, 1]]) == (3, [3, 1])


def test_bang_rong_va_khong_co_bo_sai():
    assert compare(unique_fast, unique_brute, []) is None
    assert count_failures(unique_fast, unique_brute, []) == 0
    assert compare(unique_fast, unique_brute, [[], [1], [1, 1], [1, 2, 3]]) is None


def test_ham_thu_hai_cung_co_the_sua_du_lieu():
    def drain(codes):
        result = []
        while codes:
            result.append(codes.pop(0))
        return result

    cases = [[1, 2], [3]]
    assert compare(list, drain, cases) is None
    assert compare(drain, list, cases) is None
    assert count_failures(list, drain, cases) == 0
    assert cases == [[1, 2], [3]], "bộ dữ liệu gốc phải còn nguyên dù hàm nào sửa dữ liệu"


def test_200_bo_ngau_nhien():
    rng = random.Random(23)
    cases = [[rng.randint(0, 3) for _ in range(rng.randint(0, 6))] for _ in range(200)]
    wrong = [k for k, data in enumerate(cases, 1) if sorted(set(data)) != unique_brute(list(data))]
    assert count_failures(unique_fast, unique_brute, cases) == len(wrong)
    assert compare(unique_fast, unique_brute, cases) == (wrong[0], cases[wrong[0] - 1])
    assert count_failures(unique_fixed, unique_brute, cases) == 0
