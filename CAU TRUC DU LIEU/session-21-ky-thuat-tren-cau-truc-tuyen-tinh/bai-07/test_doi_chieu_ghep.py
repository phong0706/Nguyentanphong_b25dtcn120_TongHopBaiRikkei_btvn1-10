from doi_chieu_ghep import find_hash, adjacent_only, brute, is_valid, cross_check, summary

CASES = [([], 500), ([480], 960), ([480, 480], 960), ([150, 320, 480, 250, 600, 410], 730),
         ([400, 100, 500, 200], 600), ([100, 500, 300, 400], 500)]


def test_kich_ban_cua_de():
    assert summary("find_hash", cross_check(find_hash, CASES)) == "find_hash: đạt mọi bộ"
    assert summary("adjacent_only", cross_check(adjacent_only, CASES)) == "adjacent_only: sai ở bộ 6"


def test_ban_doi_chieu_khong_ghep_mot_gia_voi_chinh_no():
    assert brute([480], 960) is None
    assert brute([480, 480], 960) == (0, 1)
    assert brute([150, 320], 300) is None
    assert brute([400, 100, 500, 200], 600) == (0, 3)


def test_chap_nhan_moi_cap_dung():
    prices = [400, 100, 500, 200]
    assert is_valid(prices, 600, (0, 3)) and is_valid(prices, 600, (1, 2))
    assert not is_valid(prices, 600, None)
    assert is_valid(prices, 5000, None) and not is_valid(prices, 5000, (0, 1))


def test_tu_choi_cap_khong_hop_le():
    prices = [400, 100, 500, 200]
    assert not is_valid(prices, 600, (3, 0)), "vị trí đầu phải nhỏ hơn vị trí sau"
    assert not is_valid(prices, 600, (0, 0))
    assert not is_valid(prices, 600, (0, 1)), "tổng 500 khác 600"
    assert not is_valid(prices, 600, (1, 4)), "vị trí 4 nằm ngoài list"
    assert not is_valid([300, 300], 600, (-1, 1)), "vị trí âm không hợp lệ"


def test_ham_luon_tra_none_va_ham_tra_cap_dau():
    assert cross_check(lambda prices, budget: None, CASES) == [3, 4, 5, 6]
    assert cross_check(lambda prices, budget: (0, 1), CASES) == [1, 2, 4, 5, 6]
    assert cross_check(brute, CASES) == []
