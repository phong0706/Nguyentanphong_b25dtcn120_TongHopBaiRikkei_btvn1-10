from nhap_hang_ai import restock_list, restock_line


def test_hai_ma_ton_it_nhat():
    assert restock_list([("SP01", 9), ("SP02", 2), ("SP03", 5), ("SP04", 12)], 2) == ["SP02", "SP03"]


def test_dong_goi_y():
    assert restock_line([("SP01", 9), ("SP02", 2), ("SP03", 5)], 3) == "Cần nhập trước: SP02, SP03, SP01"


def test_k_bang_0():
    assert restock_list([("SP01", 9)], 0) == []
