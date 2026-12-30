from chay_bang_test import find_product, find_product_v1, run_table, TABLE, SHELF


def test_kich_ban_cua_de():
    assert run_table(find_product_v1, TABLE) == [
        "dòng 1: lỗi IndexError",
        "dòng 2: đạt",
        "dòng 3: đạt",
        "dòng 4: không đạt, trả None, mong đợi 3",
        "dòng 5: đạt",
        "dòng 6: đạt",
        "2 failed, 4 passed",
    ]
    assert run_table(find_product, TABLE)[-1] == "0 failed, 6 passed"


def test_bang_rong():
    assert run_table(find_product, []) == ["0 failed, 0 passed"]


def test_danh_so_tu_1():
    assert run_table(find_product, [((SHELF, "C3"), 2)]) == ["dòng 1: đạt", "0 failed, 1 passed"]


def test_dong_sau_dong_sai_van_duoc_chay():
    calls = []

    def spy(value):
        calls.append(value)
        return value

    lines = run_table(spy, [((1,), 1), ((2,), 99), ((3,), 98), ((4,), 4)])
    assert calls == [1, 2, 3, 4], "phải chạy đủ bốn dòng, kể cả sau dòng không đạt"
    assert lines == ["dòng 1: đạt", "dòng 2: không đạt, trả 2, mong đợi 99", "dòng 3: không đạt, trả 3, mong đợi 98", "dòng 4: đạt", "2 failed, 2 passed"]


def test_ham_bao_loi_khong_lam_dung_bang():
    def picky(value):
        if value == 0:
            raise ZeroDivisionError("chia cho 0")
        if value < 0:
            raise ValueError("số âm")
        return 10 // value

    lines = run_table(picky, [((0,), None), ((5,), 2), ((-1,), None), ((3,), 3)])
    assert lines == ["dòng 1: lỗi ZeroDivisionError", "dòng 2: đạt", "dòng 3: lỗi ValueError", "dòng 4: đạt", "2 failed, 2 passed"]


def test_chuoi_duoc_in_co_dau_nhay():
    assert run_table(str.upper, [(("sp01",), "SP02")]) == ["dòng 1: không đạt, trả 'SP01', mong đợi 'SP02'", "1 failed, 0 passed"]


def test_khong_sua_ham_dang_kiem_thu():
    assert find_product_v1(SHELF, "D4") is None and find_product(SHELF, "D4") == 3
