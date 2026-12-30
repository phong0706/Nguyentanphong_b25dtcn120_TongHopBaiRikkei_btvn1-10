from kiem_tra_bao_loi import expect_error, set_price


def test_kich_ban_cua_de():
    prices = {"SP01": 30, "SP02": 55}
    assert expect_error(set_price, (prices, "SP01", 0), ValueError, "lớn hơn 0") == "đạt"
    assert expect_error(set_price, (prices, "SP99", 50), KeyError) == "đạt"
    assert expect_error(set_price, (prices, "SP01", "ba mươi"), ValueError) == "không đạt: báo TypeError, chờ ValueError"
    assert expect_error(set_price, (prices, "SP01", 45), ValueError) == "không đạt: không báo lỗi, chờ ValueError"
    assert expect_error(set_price, (prices, "SP01", -5), ValueError, "phải là số") == "không đạt: lời báo lỗi 'giá phải lớn hơn 0' không chứa 'phải là số'"


def test_khong_bao_loi_la_khong_dat():
    assert expect_error(len, ([1, 2],), TypeError) == "không đạt: không báo lỗi, chờ TypeError"
    assert expect_error(len, ([1, 2],), TypeError, "bất kỳ") == "không đạt: không báo lỗi, chờ TypeError"


def test_loai_loi_khac_la_khong_dat():
    assert expect_error([].pop, (), KeyError) == "không đạt: báo IndexError, chờ KeyError"
    assert expect_error(int, ("abc",), TypeError) == "không đạt: báo ValueError, chờ TypeError"
    assert expect_error({}.pop, ("SP01",), IndexError) == "không đạt: báo KeyError, chờ IndexError"


def test_dung_loai_loi():
    assert expect_error([].pop, (), IndexError) == "đạt"
    assert expect_error([].pop, (), IndexError, "empty list") == "đạt"
    assert expect_error(int, ("abc",), ValueError, "abc") == "đạt"


def test_loi_go_nham_ten_khong_duoc_tinh_la_dat():
    class Stack:
        def pop(self):
            raise IndexError("ngăn xếp rỗng")

    stack = Stack()
    assert expect_error(lambda: stack.pop_top(), (), IndexError) == "không đạt: báo AttributeError, chờ IndexError"
    assert expect_error(lambda: stack.pop(), (), IndexError, "ngăn xếp rỗng") == "đạt"


def test_lop_loi_cha_van_bat_duoc_lop_con():
    assert expect_error([].pop, (), LookupError) == "đạt"
