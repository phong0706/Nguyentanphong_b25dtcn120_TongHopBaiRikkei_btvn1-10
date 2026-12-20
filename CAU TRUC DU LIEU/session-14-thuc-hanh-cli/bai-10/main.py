"""Chương trình menu dòng lệnh hồ sơ bồi thường Bảo Việt. Chạy: python main.py"""
from ho_so_trung import make_claims, duplicates_fast, add_claim, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BẢO VIỆT - HỒ SƠ BỒI THƯỜNG =====")
    print("1. Xem số hồ sơ")
    print("2. Nhận hồ sơ mới")
    print("3. Danh sách hồ sơ trùng")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
