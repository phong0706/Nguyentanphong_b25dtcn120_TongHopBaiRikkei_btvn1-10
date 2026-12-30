from phieu_phan_bien import TABLE, ai_best_a, ai_best_b, ai_best_c, ai_best_d, best_brute, compare_step, decide, make_cases, review, side_effect_step, table_step

SAVED = [(([], 0), []), (([7], 1), [7]), (([5, 5, 5], 2), [5, 5]), (([3, 9, 4], 2), [9, 4]), (([3, 9], 5), [9, 3]), (([3, 9], 0), [])]


def test_table_step():
    assert table_step(ai_best_d, TABLE) == []
    assert table_step(ai_best_a, TABLE) == []
    assert table_step(ai_best_b, TABLE) == [5]
    assert table_step(ai_best_c, TABLE) == [4, 5, 6]
    assert table_step(lambda sales, k: None, TABLE) == [1, 2, 3, 4, 5, 6]
    assert table_step(ai_best_d, []) == []


def test_compare_step():
    cases = [([3, 9], 1), ([3, 9], 2), ([3, 9], 3), ([], 0)]
    assert compare_step(ai_best_d, best_brute, cases) == 0
    assert compare_step(ai_best_b, best_brute, cases) == 1
    assert compare_step(ai_best_c, best_brute, cases) == 2
    assert compare_step(ai_best_a, best_brute, cases) == 0
    assert compare_step(ai_best_a, best_brute, []) == 0


def test_side_effect_step():
    assert side_effect_step(ai_best_a, TABLE) == [4, 5, 6]
    assert side_effect_step(ai_best_b, TABLE) == []
    assert side_effect_step(ai_best_d, TABLE) == []

    def pop_then_fail(sales, k):
        sales.pop()
        raise ValueError("hỏng")

    assert side_effect_step(pop_then_fail, [(([1], 1), [1]), (([], 0), [])]) == [1]


def test_cac_buoc_khong_lam_hong_bang():
    table_step(ai_best_a, TABLE)
    side_effect_step(ai_best_a, TABLE)
    cases = [([3, 9, 4], 2)]
    compare_step(ai_best_a, best_brute, cases)
    assert TABLE == SAVED and cases == [([3, 9, 4], 2)]


def test_decide():
    assert decide([], 0, 200, []) == "giữ"
    assert decide([], 0, 200, [4]) == "sửa"
    assert decide([5], 12, 200, []) == "sửa"
    assert decide([5], 0, 200, []) == "sửa"
    assert decide([1], 100, 200, []) == "sửa"
    assert decide([1], 101, 200, []) == "loại bỏ"
    assert decide([], 0, 0, []) == "giữ"


def test_review_kich_ban():
    cases = make_cases(23, 200)
    assert review("ai_best_a", ai_best_a, best_brute, TABLE, cases) == ["ai_best_a", "  B2 test biên: 6/6 dòng đạt", "  B3 đối chiếu: sai 0/200 bộ", "  tác dụng phụ: sửa dữ liệu ở dòng 4, 5, 6", "  quyết định: sửa"]
    assert review("ai_best_d", ai_best_d, best_brute, TABLE, cases) == ["ai_best_d", "  B2 test biên: 6/6 dòng đạt", "  B3 đối chiếu: sai 0/200 bộ", "  tác dụng phụ: không", "  quyết định: giữ"]
    b = review("ai_best_b", ai_best_b, best_brute, TABLE, cases)
    wrong_b = sum(1 for sales, k in cases if k > len(sales))
    assert b == ["ai_best_b", "  B2 test biên: 5/6 dòng đạt, không đạt: dòng 5", f"  B3 đối chiếu: sai {wrong_b}/200 bộ", "  tác dụng phụ: không", "  quyết định: sửa"]
    c = review("ai_best_c", ai_best_c, best_brute, TABLE, cases)
    assert c[1] == "  B2 test biên: 3/6 dòng đạt, không đạt: dòng 4, 5, 6" and c[3] == "  tác dụng phụ: không" and c[4] == "  quyết định: loại bỏ"
