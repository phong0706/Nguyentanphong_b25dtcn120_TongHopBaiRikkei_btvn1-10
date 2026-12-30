from bang_test_ton_kho import BUGGY, CASES, GROUPS, WEAK, first_kill, groups_of, low_stock, missing_groups, table_report

ROW = lambda stock, threshold, expected: ((stock, threshold), expected)


def test_groups_of():
    assert groups_of(ROW([], 5, [])) == ["rỗng"]
    assert groups_of(ROW([("A", 9)], 5, [])) == ["một phần tử", "không tồn tại"]
    assert groups_of(ROW([("A", 1)], 5, ["A"])) == ["một phần tử"]
    assert groups_of(ROW([("B", 2), ("A", 2), ("C", 7)], 5, ["A", "B"])) == ["có trùng"]
    assert groups_of(ROW([("A", 1), ("B", 2)], 5, ["A", "B"])) == ["đã xếp hoặc đảo ngược"]
    assert groups_of(ROW([("C", 6), ("B", 6), ("A", 6)], 5, [])) == ["có trùng", "đã xếp hoặc đảo ngược", "không tồn tại"]
    assert groups_of(ROW([("B", 1), ("C", 2), ("A", 3)], 5, ["A", "B", "C"])) == []


def test_missing_groups():
    assert missing_groups([]) == GROUPS
    assert missing_groups(WEAK) == ["rỗng", "một phần tử", "có trùng", "không tồn tại"]
    assert missing_groups([ROW([], 1, []), ROW([("A", 9)], 5, [])]) == ["có trùng", "đã xếp hoặc đảo ngược"]


def test_first_kill():
    assert first_kill(WEAK, low_stock) is None
    assert first_kill([ROW([("A", 1)], 5, ["A"]), ROW([("A", 5)], 5, [])], BUGGY[0]) == 2
    assert first_kill([ROW([("B", 1), ("A", 1)], 5, ["A", "B"])], BUGGY[1]) == 1
    assert first_kill([ROW([("A", 1)], 5, ["A"]), ROW([("A", 1)], 5, ["A"]), ROW([], 5, [])], BUGGY[2]) == 3
    assert first_kill([ROW([("A", 0)], 5, ["A"])], BUGGY[3]) == 1
    assert first_kill([], BUGGY[0]) is None


def test_first_kill_khong_lam_hong_bang():
    def destroy(stock, threshold):
        stock.clear()
        return []

    table = [ROW([("A", 9)], 5, [])]
    assert first_kill(table, destroy) is None
    assert table == [ROW([("A", 9)], 5, [])]


def test_table_report_bang_cua_dong_nghiep():
    assert table_report(WEAK, low_stock, BUGGY) == [
        "2 dòng, bản đúng: đạt cả",
        "nhóm còn thiếu: rỗng, một phần tử, có trùng, không tồn tại",
        "bản lỗi 1: LỌT", "bản lỗi 2: LỌT", "bản lỗi 3: LỌT", "bản lỗi 4: LỌT",
    ]
    bad = [ROW([("A", 1)], 5, [])]
    assert table_report(bad, low_stock, [])[0] == "1 dòng, bản đúng: sai ở dòng 1"


def test_bang_cua_ban_dung_voi_ban_dung():
    assert CASES, "bảng CASES còn trống"
    assert first_kill(CASES, low_stock) is None, "có dòng ghi sai kết quả mong đợi"


def test_bang_cua_ban_du_nam_nhom():
    assert missing_groups(CASES) == []


def test_bang_cua_ban_bat_du_bon_ban_loi():
    for number, func in enumerate(BUGGY, 1):
        assert first_kill(CASES, func) is not None, f"bản lỗi {number} lọt qua bảng của bạn"


def test_bang_cua_ban_gon():
    assert 5 <= len(CASES) <= 8, "bảng cần từ 5 đến 8 dòng"
    assert len({repr(case) for case in CASES}) == len(CASES), "có hai dòng giống hệt nhau"
