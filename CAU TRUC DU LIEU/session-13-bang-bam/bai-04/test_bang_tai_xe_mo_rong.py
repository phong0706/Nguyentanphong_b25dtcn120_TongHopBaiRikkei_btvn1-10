from bang_tai_xe_mo_rong import DriverIndex


def index_of(n):
    index = DriverIndex()
    for i in range(n):
        index.put("TX%04d" % (1001 + i), i)
    return index


def test_he_so_tai_la_so_thuc():
    assert index_of(6).load_factor() == 0.75
    assert index_of(3).load_factor() == 0.375


def test_chua_vuot_nguong_thi_chua_mo_rong():
    assert index_of(6)._capacity == 8


def test_vuot_nguong_thi_gap_doi():
    index = index_of(7)
    assert index._capacity == 16 and len(index._buckets) == 16
    assert index.size() == 7 and index.load_factor() == 7 / 16


def test_mo_rong_giu_du_cap_va_dung_o():
    index = index_of(100)
    assert index._capacity == 256 and index.size() == 100
    assert all(index.get("TX%04d" % (1001 + i)) == i for i in range(100))
    for number, bucket in enumerate(index._buckets):
        for key, _ in bucket:
            assert index._index(key) == number


def test_cap_nhat_khong_mo_rong():
    index = index_of(6)
    for _ in range(20):
        index.put("TX1001", "mới")
    assert index._capacity == 8 and index.size() == 6
