from gop_khach_ai import merge_guests, count_shared, summary


def test_gop_co_ban():
    assert merge_guests(["KH07", "KH11", "KH20", "KH07"], ["KH11", "KH35", "KH20"]) == ["KH07", "KH11", "KH20", "KH35"]


def test_dem_khach_chung():
    assert count_shared(["KH07", "KH11", "KH20"], ["KH11", "KH35", "KH20"]) == 2
    assert summary(["KH07", "KH11", "KH20"], ["KH11", "KH35", "KH20"]) == "Gộp: 4 khách | Trùng giữa hai đại lý: 2"


def test_danh_sach_rong():
    assert merge_guests([], []) == [] and count_shared([], ["KH07"]) == 0
