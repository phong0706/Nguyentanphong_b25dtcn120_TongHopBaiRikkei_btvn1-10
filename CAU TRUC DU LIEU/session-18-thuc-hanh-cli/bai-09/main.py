"""Chương trình menu dòng lệnh sổ giao dịch VNPAY. Chạy: python main.py"""
from so_giao_dich import Book, make_rows, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VNPAY - SỔ GIAO DỊCH QR =====")
    print("1. Xem sổ giao dịch")
    print("2. Nhận một lô giao dịch")
    print("3. Xem giao dịch trong khung giờ")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. 08:00:05 | QR1003 | 150000 đ"."""
    for k, (time, code, amount) in enumerate(rows, 1):
        print("%d. %s | %s | %d đ" % (k, time, code, amount))


def main():
    """Vòng lặp menu, dùng Book; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
