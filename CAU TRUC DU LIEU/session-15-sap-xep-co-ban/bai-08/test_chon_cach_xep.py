from chon_cach_xep import count_out_of_order, choose_algorithm


def test_dem_cap_lech():
    assert count_out_of_order([75, 129, 99, 149, 199]) == 1
    assert count_out_of_order([459, 389, 259, 149, 99]) == 4
    assert count_out_of_order([259, 99, 149, 389, 129, 459]) == 2


def test_gia_bang_nhau_khong_tinh():
    assert count_out_of_order([75, 99, 99, 129]) == 0
    assert count_out_of_order([5, 5, 5]) == 0


def test_rong_va_mot_phan_tu():
    assert count_out_of_order([]) == 0 and count_out_of_order([120]) == 0
    assert choose_algorithm([]) == "Đã xếp: không cần xếp"
    assert choose_algorithm([120]) == "Đã xếp: không cần xếp"


def test_goi_y():
    assert choose_algorithm([75, 99, 99, 129, 149]) == "Đã xếp: không cần xếp"
    assert choose_algorithm([75, 129, 99, 149, 199]) == "Gần xếp xong: Insertion sort"
    assert choose_algorithm([459, 389, 259, 149, 99]) == "Xếp ngược: đảo list"
    assert choose_algorithm([9, 1, 8, 2, 7, 3]) == "Xáo trộn: sorted()"


def test_hai_phan_tu():
    assert choose_algorithm([10, 20]) == "Đã xếp: không cần xếp"
    assert choose_algorithm([20, 10]) == "Xếp ngược: đảo list"
    assert choose_algorithm([20, 20]) == "Đã xếp: không cần xếp"
