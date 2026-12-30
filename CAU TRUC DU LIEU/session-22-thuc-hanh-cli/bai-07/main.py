"""Chương trình menu dòng lệnh đếm cách ghép sản phẩm theo mã giảm giá Sendo. Chạy: python main.py"""
from dem_cach_ghep import make_prices, check_voucher, choose, count_many, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SENDO - ĐẾM CÁCH DÙNG HẾT MÃ GIẢM GIÁ =====")
    print("1. Xem giá sản phẩm")
    print("2. Chọn giải pháp")
    print("3. Đếm cho một mã giảm giá")
    print("4. Đếm cho nhiều mã")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
