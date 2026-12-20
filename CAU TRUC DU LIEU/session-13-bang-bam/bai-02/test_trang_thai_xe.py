from trang_thai_xe import VehicleBoard


def test_cap_nhat_khong_tang_so_xe():
    board = VehicleBoard()
    board.put("XE1001", "Sẵn sàng")
    board.put("XE1001", "Đang chở khách")
    assert board.size() == 1


def test_get_tra_trang_thai_moi_nhat():
    board = VehicleBoard()
    for status in ("Sẵn sàng", "Đang chở khách", "Đang sạc"):
        board.put("XE1001", status)
    assert board.get("XE1001") == "Đang sạc"
    assert board.get("XE7777", "không có") == "không có"


def test_cap_la_list():
    board = VehicleBoard()
    board.put("XE1002", "Sẵn sàng")
    assert board._buckets[board._index("XE1002")] == [["XE1002", "Sẵn sàng"]]


def test_hai_xe_cung_o():
    board = VehicleBoard()
    board.put("XE1001", "Sẵn sàng")
    board.put("XE1009", "Sẵn sàng")
    board.put("XE1009", "Đang sạc")
    assert board._index("XE1001") == board._index("XE1009")
    assert board.get("XE1001") == "Sẵn sàng" and board.get("XE1009") == "Đang sạc"
    assert len(board._buckets[board._index("XE1001")]) == 2


def test_dem_trang_thai_sau_nhieu_lan_cap_nhat():
    board = VehicleBoard(256)
    for round_no in range(100):
        for i in range(100):
            board.put("XE%04d" % i, "Sẵn sàng" if (i + round_no) % 2 else "Đang chở khách")
    assert board.size() == 100
    assert board.count_status("Sẵn sàng") == 50 and board.count_status("Đang chở khách") == 50
