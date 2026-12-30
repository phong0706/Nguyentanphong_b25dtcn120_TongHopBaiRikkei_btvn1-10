"""Chương trình menu dòng lệnh sổ tour Vietravel. Chạy: python main.py"""
from so_tour import TourBook, make_rows, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETRAVEL - LỊCH KHỞI HÀNH TOUR =====")
    print("1. Xem lịch tour")
    print("2. Thêm tour")
    print("3. Đặt chỗ")
    print("4. Tìm tour gần nhất còn đủ chỗ")
    print("5. Đếm tour trong khoảng ngày")
    print("6. Đo bản cũ và bản mới")
    print("7. Thoát")


def main():
    """Vòng lặp menu dùng TourBook; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
