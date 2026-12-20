"""Chương trình menu dòng lệnh bán hàng Phúc Long. Chạy: python main.py"""
from ban_hang import make_menu, money, sell, shift_report, best_sellers


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PHÚC LONG - QUẦY BÁN =====")
    print("1. Xem thực đơn")
    print("2. Bán món")
    print("3. Thống kê ca")
    print("4. Món bán chạy nhất")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
