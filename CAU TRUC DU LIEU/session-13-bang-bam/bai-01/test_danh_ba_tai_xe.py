from danh_ba_tai_xe import DriverTable


def spec_index(code, capacity):
    h = 0
    for ch in code:
        h = h * 31 + ord(ch)
    return h % capacity


def test_index_theo_dac_ta():
    table = DriverTable()
    for code in ("TX1001", "TX1010", "TX2100", "TX1009"):
        assert table._index(code) == spec_index(code, 8)


def test_index_dung_so_o_cua_bang():
    table = DriverTable(16)
    assert table._index("TX1009") == 12
    assert all(table._index("TX%04d" % i) == spec_index("TX%04d" % i, 16) for i in range(200))


def test_doi_cho_chu_so_thi_khac_o():
    table = DriverTable(16)
    assert table._index("TX1001") != table._index("TX1010")
    assert table._index("TX1200") != table._index("TX2100")


def test_them_va_tra():
    table = DriverTable(16)
    table.put("TX1001", "An")
    table.put("TX1010", "Bình")
    table.put("TX1001", "An (ca tối)")
    assert table.get("TX1001") == "An (ca tối)" and table.get("TX1010") == "Bình"
    assert table.get("TX9999", "không có") == "không có" and table._size == 2


def test_20000_tai_xe_rai_deu():
    table = DriverTable(32768)
    for i in range(20000):
        table.put("TX%05d" % i, i)
    assert table.longest_bucket() <= 10, "có ô chứa quá nhiều tài xế"
    assert table.used_buckets() > 5000
    assert table.get("TX12345") == 12345
