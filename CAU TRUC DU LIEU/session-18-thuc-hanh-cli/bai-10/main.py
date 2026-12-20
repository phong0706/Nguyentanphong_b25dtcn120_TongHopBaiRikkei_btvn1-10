"""Chương trình menu dòng lệnh xếp hạng cửa hàng Thế Giới Di Động. Chạy: python main.py"""
from xep_hang_cua_hang import ALLOWED, Report, make_stores, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== THẾ GIỚI DI ĐỘNG - XẾP HẠNG CỬA HÀNG =====")
    print("1. Xếp hạng theo tiêu chí")
    print("2. Xem k cửa hàng dẫn đầu")
    print("3. Cập nhật số liệu cửa hàng")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. TG02 | TP.HCM | 1250 triệu | 520 đơn | 4.4 điểm"."""
    for k, (code, province, revenue, orders, score) in enumerate(rows, 1):
        print("%d. %s | %s | %d triệu | %d đơn | %.1f điểm" % (k, code, province, revenue, orders, score))


def main():
    """Vòng lặp menu, dùng Report; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
