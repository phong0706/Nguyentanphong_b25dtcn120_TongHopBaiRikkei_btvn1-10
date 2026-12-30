from kiem_tra_tac_dung_phu import ai_cheapest, ai_first, ai_merge, ai_restock, check_input, total


def test_kich_ban_cua_de():
    assert check_input(total, ([30, 10, 20],)) == "giữ nguyên dữ liệu"
    assert check_input(ai_cheapest, ([30, 10, 20], 2)) == "sửa tham số thứ 1: [30, 10, 20] → [10, 20, 30]"
    assert check_input(ai_merge, ([101, 102], [201])) == "sửa tham số thứ 1: [101, 102] → [101, 102, 201]"
    assert check_input(ai_merge, ([101, 102], [])) == "giữ nguyên dữ liệu"
    assert check_input(ai_restock, ({"SP01": 5}, "SP02", 3)) == "sửa tham số thứ 1: {'SP01': 5} → {'SP01': 5, 'SP02': 3}"
    assert check_input(ai_first, ([],)) == "giữ nguyên dữ liệu (hàm báo IndexError)"


def test_tham_so_thu_hai_bi_sua():
    def move(source, target):
        target.append(source[0])

    assert check_input(move, ([7, 8], [])) == "sửa tham số thứ 2: [] → [7]"


def test_bao_tham_so_dau_tien_bi_sua():
    def swap_first(a, b):
        a[0], b[0] = b[0], a[0]

    assert check_input(swap_first, ([1], [2])) == "sửa tham số thứ 1: [1] → [2]"


def test_ham_vua_sua_vua_bao_loi():
    def drain(codes):
        while True:
            codes.pop()

    assert check_input(drain, ([1, 2, 3],)) == "sửa tham số thứ 1: [1, 2, 3] → [] (hàm báo IndexError)"


def test_tham_so_khong_phai_list():
    assert check_input(max, (3, 9)) == "giữ nguyên dữ liệu"
    assert check_input(sorted, ([3, 1, 2],)) == "giữ nguyên dữ liệu"
    assert check_input(len, ("SP01",)) == "giữ nguyên dữ liệu"
    assert check_input(lambda: 5, ()) == "giữ nguyên dữ liệu"


def test_dict_bi_xoa_khoa():
    assert check_input(lambda stock: stock.pop("SP01"), ({"SP01": 5, "SP02": 1},)) == "sửa tham số thứ 1: {'SP01': 5, 'SP02': 1} → {'SP02': 1}"


def test_sua_roi_tra_lai_nhu_cu():
    def sort_back(prices):
        saved = list(prices)
        prices.sort()
        prices[:] = saved

    assert check_input(sort_back, ([3, 1, 2],)) == "giữ nguyên dữ liệu"
