"""Chương trình menu dòng lệnh sao kê BIDV. Chạy: python main.py"""
from sao_ke import Statement, make_rows, money, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BIDV - SAO KÊ TÀI KHOẢN =====")
    print("1. Xem sao kê")
    print("2. Thêm giao dịch")
    print("3. Tra giao dịch theo khoảng ngày")
    print("4. Đo so sánh hai cách tra")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "2026-12-01 | GD0001 | 15.000.000đ | Nhận lương"."""
    for date, code, amount, note in rows:
        print("%s | %s | %s | %s" % (date, code, money(amount), note))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
