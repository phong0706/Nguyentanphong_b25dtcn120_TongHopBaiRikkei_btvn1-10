"""Chương trình menu dòng lệnh bảng giao dịch lớn MB Bank. Chạy: python main.py"""
from giao_dich_lon import make_ledger, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MB BANK - GIAO DỊCH LỚN TRONG NGÀY =====")
    print("1. Ghi giao dịch")
    print("2. Xem k giao dịch lớn nhất")
    print("3. Hủy giao dịch")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu dùng bản mới Ledger; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
