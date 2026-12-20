from gom_chuyen import group_by_district, busiest

TRIPS = [("CX101", "Ba Đình"), ("CX102", "Cầu Giấy"), ("CX103", "Ba Đình"), ("CX104", "Long Biên"),
         ("CX105", "Cầu Giấy"), ("CX106", "Ba Đình"), ("CX107", "Gia Lâm")]


def test_moi_quan_mot_list_rieng():
    groups = group_by_district(TRIPS, ["Ba Đình", "Cầu Giấy", "Hai Bà Trưng"])
    assert groups["Ba Đình"] == ["CX101", "CX103", "CX106"]
    assert groups["Cầu Giấy"] == ["CX102", "CX105"]
    assert groups["Hai Bà Trưng"] == []


def test_khac_gom_du_va_dung_cuoi():
    groups = group_by_district(TRIPS, ["Ba Đình", "Cầu Giấy"])
    assert groups["Khác"] == ["CX104", "CX107"]
    assert list(groups) == ["Ba Đình", "Cầu Giấy", "Khác"]


def test_khong_co_khac_khi_khong_can():
    groups = group_by_district([("CX1", "Ba Đình")], ["Ba Đình"])
    assert groups == {"Ba Đình": ["CX1"]}


def test_quan_dong_nhat():
    assert busiest(group_by_district(TRIPS, ["Ba Đình", "Cầu Giấy", "Hai Bà Trưng"])) == "Ba Đình"
    assert busiest({"Tây Hồ": ["A"], "Hoàn Kiếm": ["B"], "Bắc Từ Liêm": []}) == "Tây Hồ"
    assert busiest({}) is None


def test_nhieu_chuyen():
    trips = [("CX%06d" % i, "Q%d" % (i % 30)) for i in range(60000)]
    groups = group_by_district(trips, ["Q%d" % i for i in range(20)])
    assert len(groups["Q0"]) == 2000 and len(groups["Khác"]) == 20000
