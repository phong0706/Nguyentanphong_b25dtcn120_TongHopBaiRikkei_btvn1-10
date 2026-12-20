"""Chương trình menu dòng lệnh lịch suất chiếu CGV. Chạy: python main.py"""
from suat_chieu import make_shows, sort_shows, book, still_open


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV - LỊCH SUẤT CHIẾU =====")
    print("1. Xem lịch theo tiêu chí")
    print("2. Đặt vé")
    print("3. Xem suất còn vé")
    print("4. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. S02 | 09:15 | P1 | Doraemon | 120 ghế"."""
    for k, (code, film, time, room, seats) in enumerate(rows, 1):
        print("%d. %s | %s | P%d | %s | %d ghế" % (k, code, time, room, film, seats))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
