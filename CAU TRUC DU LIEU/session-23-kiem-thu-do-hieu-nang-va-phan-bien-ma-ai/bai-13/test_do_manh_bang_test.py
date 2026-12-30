from do_manh_bang_test import MUTANTS, TABLE, WEAK, bulk_price, killed_by, minimize, score_line, survivors, useless_rows

A = lambda x, y: x + y
B = lambda x, y: x * y
C = lambda x, y: x - y


def boom(x, y):
    raise ZeroDivisionError


def test_bang_co_san_dung_voi_ban_dung():
    assert all(bulk_price(*args) == expected for args, expected in TABLE + WEAK)


def test_killed_by():
    assert killed_by(((10, 20), 190), MUTANTS) == [1, 3]
    assert killed_by(((50, 20), 900), MUTANTS) == [2, 4]
    assert killed_by(((0, 20), 0), MUTANTS) == [5]
    assert killed_by(((5, 20), 100), MUTANTS) == []
    assert killed_by(((2, 2), 4), [A, B, C, boom]) == [3, 4]
    assert killed_by(((2, 2), 4), []) == []


def test_survivors():
    assert survivors(TABLE, MUTANTS) == []
    assert survivors(WEAK, MUTANTS) == [1, 2, 3, 5]
    assert survivors([], MUTANTS) == [1, 2, 3, 4, 5]
    assert survivors([((2, 2), 4)], [A, B]) == [1, 2]
    assert survivors([((2, 2), 4), ((3, 3), 9)], [A, B, C]) == [2]


def test_score_line():
    assert score_line(TABLE, MUTANTS) == "điểm đột biến 5/5 (100%), lọt: không"
    assert score_line(WEAK, MUTANTS) == "điểm đột biến 1/5 (20%), lọt: bản 1, bản 2, bản 3, bản 5"
    assert score_line([((3, 3), 9)], [A, B, C]) == "điểm đột biến 2/3 (66%), lọt: bản 2"
    assert score_line(TABLE, []) == "điểm đột biến 0/0 (100%), lọt: không"


def test_useless_rows():
    assert useless_rows(TABLE, MUTANTS) == [1, 3, 8]
    assert useless_rows(WEAK, MUTANTS) == [1, 2, 3]
    assert useless_rows([], MUTANTS) == []


def test_minimize():
    assert minimize(TABLE, MUTANTS) == [2, 4, 6]
    assert minimize(WEAK, MUTANTS) == [4]
    assert minimize([], MUTANTS) == [] and minimize(TABLE, []) == []
    assert minimize([((5, 20), 100)], MUTANTS) == []


def test_minimize_hoa_thi_chon_dong_truoc_va_theo_loi_ich_con_lai():
    cases = [((3, 3), 9), ((3, 3), 6), ((2, 2), 4), ((0, 5), 5)]
    mutants = [A, B, C, boom]
    assert [killed_by(case, mutants) for case in cases] == [[1, 3, 4], [2, 3, 4], [3, 4], [2, 3, 4]]
    assert minimize(cases, mutants) == [1, 2]
    assert minimize(list(reversed(cases)), mutants) == [1, 4]


def test_minimize_dem_ban_loi_chua_bi_bat():
    def wrong_on(quantities):
        return lambda quantity, price: 1 if quantity in quantities else 0

    mutants = [wrong_on({1}), wrong_on({1, 2}), wrong_on({1, 2}), wrong_on({1, 2}), wrong_on({3}), wrong_on({3}), wrong_on({2})]
    cases = [((1, 0), 0), ((2, 0), 0), ((3, 0), 0)]
    assert [killed_by(case, mutants) for case in cases] == [[1, 2, 3, 4], [2, 3, 4, 7], [5, 6]]
    assert minimize(cases, mutants) == [1, 3, 2], "sau dòng 1, dòng 3 bắt thêm 2 bản, dòng 2 chỉ bắt thêm 1"


def test_bang_rut_gon_van_bat_du():
    chosen = minimize(TABLE, MUTANTS)
    assert survivors([TABLE[number - 1] for number in chosen], MUTANTS) == []
    assert TABLE[0] == ((5, 20), 100) and len(TABLE) == 8
