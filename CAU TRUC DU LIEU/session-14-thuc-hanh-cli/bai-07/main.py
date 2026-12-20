"""Chương trình menu dòng lệnh tìm vé Vexere. Chạy: python main.py"""
from tim_ve import SearchV1, SearchV2, make_station, find_message, book_ticket, switch, benchmark

SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VEXERE - TÌM VÉ XE KHÁCH =====")
    print("1. Tìm chuyến còn chỗ")
    print("2. Giữ chỗ")
    print("3. Chọn giải pháp tìm kiếm")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
