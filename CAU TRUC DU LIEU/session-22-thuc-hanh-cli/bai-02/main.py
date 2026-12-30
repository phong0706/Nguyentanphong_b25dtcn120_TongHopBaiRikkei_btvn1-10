"""Chương trình menu dòng lệnh báo cáo số vé Galaxy Cinema. Chạy: python main.py"""
from doanh_thu_rap import make_sales, check_day, build_prefix, tickets_between, average_between, add_day


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - SỐ VÉ THEO KHOẢNG NGÀY =====")
    print("1. Xem số vé từng ngày")
    print("2. Tổng vé trong khoảng ngày")
    print("3. Trung bình trong khoảng ngày")
    print("4. Thêm ngày mới")
    print("5. Thoát")


def ask_range(days):
    """Có sẵn. Hỏi ngày đầu, ngày cuối; trả (first, last)."""
    first = check_day(input("Từ ngày: "), days)
    return first, check_day(input("Đến ngày: "), days)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>". Mảng cộng dồn dựng MỘT lần khi bắt đầu."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
