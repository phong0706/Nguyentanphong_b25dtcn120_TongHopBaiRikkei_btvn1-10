import pytest
from phong_do import make_data, count, growth, recommend


def test_bon_loai_du_lieu():
    data = make_data("xáo trộn", 100)
    assert data == make_data("xáo trộn", 100) and len(set(data)) == 100
    assert make_data("đã xếp", 100) == sorted(data)
    assert make_data("xếp ngược", 100) == sorted(data, reverse=True)
    near = make_data("gần xếp xong", 100)
    assert sorted(near) == sorted(data) and 1 <= sum(near[k] > near[k + 1] for k in range(99)) <= 5


def test_dem_dung_va_khong_sua_du_lieu():
    data = make_data("xáo trộn", 100)
    snapshot = data[:]
    assert [count(a, data) for a in ("selection", "bubble", "insertion")] == [4950, 4830, 2388]
    assert data == snapshot
    assert count("insertion", []) == 0 and count("bubble", [7]) == 0


def test_bao_cao_va_goi_y():
    assert recommend(100) == ["xáo trộn: 4950 / 4830 / 2388 -> Insertion",
                              "gần xếp xong: 4950 / 294 / 104 -> Insertion",
                              "đã xếp: 4950 / 99 / 99 -> Bubble hoặc Insertion",
                              "xếp ngược: 4950 / 4950 / 4950 -> như nhau"]


def test_ti_le_gap_doi():
    assert growth("selection", "đã xếp", 100) == "4950 -> 19900 (×4.02)"
    assert growth("insertion", "đã xếp", 100) == "99 -> 199 (×2.01)"
    assert growth("bubble", "xáo trộn", 1) == "Không đủ dữ liệu"


def test_ten_sai():
    with pytest.raises(ValueError, match="Thuật toán không hợp lệ: heap"):
        count("heap", [3, 1, 2])
    with pytest.raises(ValueError, match="Loại dữ liệu không hợp lệ: ngẫu nhiên"):
        make_data("ngẫu nhiên", 5)
