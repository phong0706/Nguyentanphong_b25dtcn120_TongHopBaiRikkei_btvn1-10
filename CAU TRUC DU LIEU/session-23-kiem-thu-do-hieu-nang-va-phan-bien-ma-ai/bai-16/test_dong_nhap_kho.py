import pytest
from dong_nhap_kho import ERROR_CASES, MESSAGES, check_error_table, coverage, parse_line, read_receipt


@pytest.mark.parametrize("line, expected", [
    ("SP01;5;20", ("SP01", 5, 20)),
    (" sp07 ; 12 ; 0", ("SP07", 12, 0)),
    ("Sp99;1;1500", ("SP99", 1, 1500)),
    ("SP00;007;010", ("SP00", 7, 10)),
])
def test_dong_hop_le(line, expected):
    assert parse_line(line) == expected


@pytest.mark.parametrize("line, text", [
    ("SP01;5", MESSAGES[0]), ("SP01;5;20;x", MESSAGES[0]), ("", MESSAGES[0]), ("SP01 5 20", MESSAGES[0]),
    ("SP1;5;20", MESSAGES[1]), ("SP001;5;20", MESSAGES[1]), ("AB01;5;20", MESSAGES[1]), ("SPxy;5;20", MESSAGES[1]), (";5;20", MESSAGES[1]),
    ("SP01;năm;20", MESSAGES[2]), ("SP01;-3;20", MESSAGES[2]), ("SP01;2.5;20", MESSAGES[2]), ("SP01;;20", MESSAGES[2]),
    ("SP01;0;20", MESSAGES[3]), ("SP01;00;20", MESSAGES[3]),
    ("SP01;5;x", MESSAGES[4]), ("SP01;5;20.5", MESSAGES[4]), ("SP01;5;", MESSAGES[4]), ("SP01;5;-1", MESSAGES[4]),
])
def test_dong_sai_bao_dung_loi(line, text):
    with pytest.raises(ValueError) as caught:
        parse_line(line)
    assert str(caught.value) == text


@pytest.mark.parametrize("line, text", [
    ("AB1;x;y", MESSAGES[1]),
    ("SP01;x;y", MESSAGES[2]),
    ("SP01;0;y", MESSAGES[3]),
    ("AB1;0", MESSAGES[0]),
])
def test_thu_tu_kiem_tra(line, text):
    with pytest.raises(ValueError, match=text):
        parse_line(line)


def test_read_receipt_kich_ban():
    receipt = ["SP01;5;20", " sp07 ; 12 ; 0", "SP02;0;15", "SP3;4;10", "SP04;ba;10", "SP05;2", "SP06;3;x"]
    items, errors = read_receipt(receipt)
    assert items == [("SP01", 5, 20), ("SP07", 12, 0)]
    assert errors == ["dòng 3: số lượng phải lớn hơn 0", "dòng 4: mã hàng không hợp lệ", "dòng 5: số lượng phải là số nguyên", "dòng 6: dòng phải có 3 cột", "dòng 7: đơn giá phải là số nguyên"]
    assert read_receipt([]) == ([], [])


def test_check_error_table():
    table = [("SP01;5", MESSAGES[0]), ("SP01;5;20", MESSAGES[0]), ("SP1;5;20", MESSAGES[2]), ("SP01;0;20", MESSAGES[3])]
    assert check_error_table(table) == [2, 3]
    assert check_error_table([]) == []
    assert check_error_table([("SP01;0;20", "lớn hơn 0")]) == [1], "lời báo phải khớp cả câu"


def test_coverage():
    assert coverage([]) == {text: 0 for text in MESSAGES}
    counts = coverage([("a", MESSAGES[0]), ("b", MESSAGES[0]), ("c", MESSAGES[4]), ("d", "lời báo lạ")])
    assert counts == {MESSAGES[0]: 2, MESSAGES[1]: 0, MESSAGES[2]: 0, MESSAGES[3]: 0, MESSAGES[4]: 1}


def test_bang_cua_ban_dat_het():
    assert ERROR_CASES, "bảng ERROR_CASES còn trống"
    assert check_error_table(ERROR_CASES) == []


def test_bang_cua_ban_phu_du_nam_loi_bao():
    counts = coverage(ERROR_CASES)
    assert all(count >= 2 for count in counts.values()), f"mỗi lời báo cần ít nhất 2 dòng: {counts}"
    lines = [line for line, text in ERROR_CASES]
    assert len(set(lines)) == len(lines), "có hai dòng phiếu giống hệt nhau"
    assert 10 <= len(ERROR_CASES) <= 16
