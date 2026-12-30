"""Chương trình menu dòng lệnh kho phô mai Pizza 4P's. Chạy: python main.py"""
from kho_pho_mai import Pantry, make_rows, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PIZZA 4P'S - KHO PHÔ MAI TỰ LÀM =====")
    print("1. Xem kho")
    print("2. Nhập lô")
    print("3. Xuất phô mai")
    print("4. Bỏ lô hết hạn")
    print("5. Đếm lô hết hạn đến một ngày")
    print("6. Đo bản cũ và bản mới")
    print("7. Thoát")


def main():
    """Vòng lặp menu dùng Pantry; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
