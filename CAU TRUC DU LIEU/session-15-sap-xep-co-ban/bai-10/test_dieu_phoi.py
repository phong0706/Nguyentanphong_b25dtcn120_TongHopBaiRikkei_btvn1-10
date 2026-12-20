import random
import time
from dieu_phoi import priority_rank, time_to_minutes, dispatch_order


def test_hang_va_gio():
    assert [priority_rank(x) for x in ("Hỏa tốc", " NHANH ", "tiêu chuẩn", "Siêu tốc", "")] == [0, 1, 2, -1, -1]
    assert [time_to_minutes(x) for x in ("08:05", "00:00", "23:59", "24:00", "8:05", "07:60", "ab:cd")] == [485, 0, 1439, -1, -1, -1, -1]


def test_thu_tu_lay_hang():
    orders = [("LZ1", "Tiêu chuẩn", "08:05"), ("LZ2", "Nhanh", "08:20"), ("LZ3", "Hỏa tốc", "09:00"),
              ("LZ4", "Nhanh", "07:55")]
    assert dispatch_order(orders) == ["LZ3 | Hỏa tốc | 09:00", "LZ4 | Nhanh | 07:55",
                                      "LZ2 | Nhanh | 08:20", "LZ1 | Tiêu chuẩn | 08:05"]


def test_cung_muc_cung_gio_ma_nho_truoc():
    orders = [("LZ1006", "Hỏa tốc", "08:40"), ("LZ0999", "hỏa tốc", "08:40"), ("LZ1003", "Hỏa tốc", "08:40")]
    assert dispatch_order(orders) == ["LZ0999 | Hỏa tốc | 08:40", "LZ1003 | Hỏa tốc | 08:40",
                                      "LZ1006 | Hỏa tốc | 08:40"]


def test_bo_qua_va_khong_sua_dau_vao():
    orders = [("LZ5", "Siêu tốc", "08:00"), ("LZ6", "Nhanh", "25:10"), ("LZ7", "Nhanh", "08:00")]
    snapshot = list(orders)
    assert dispatch_order(orders) == ["LZ7 | Nhanh | 08:00", "Bỏ qua LZ5: mức ưu tiên 'Siêu tốc' không hợp lệ",
                                      "Bỏ qua LZ6: giờ '25:10' không hợp lệ"]
    assert orders == snapshot
    assert dispatch_order([]) == ["Không có đơn"]


def test_5000_don_gan_xep_xong():
    rng = random.Random(10)
    orders = [("LZ%05d" % k, "Tiêu chuẩn", "%02d:%02d" % (k // 60 % 24, k % 60)) for k in range(5000)]
    orders = [o for o in orders if o[2] >= "00:00"]
    orders.sort(key=lambda o: (o[2], o[0]))
    orders += [("LZ9%04d" % k, "Hỏa tốc", "23:59") for k in range(3)]
    start = time.perf_counter()
    lines = dispatch_order(orders)
    assert time.perf_counter() - start < 1.0, "quá chậm với dữ liệu gần xếp xong"
    assert lines[:3] == ["LZ90000 | Hỏa tốc | 23:59", "LZ90001 | Hỏa tốc | 23:59", "LZ90002 | Hỏa tốc | 23:59"]
    assert len(lines) == 5003
