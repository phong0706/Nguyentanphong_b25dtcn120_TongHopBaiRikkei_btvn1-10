"""Chương trình menu dòng lệnh theo dõi điện tiêu thụ EVN. Chạy: python main.py"""
from dien_nang import make_usage, check_int, build_prefix, usage_between, compare_previous, peak_period, periods_over


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== EVN - ĐIỆN TIÊU THỤ THEO NGÀY =====")
    print("1. Xem chỉ số từng ngày")
    print("2. Tổng điện trong khoảng ngày")
    print("3. So với kỳ liền trước")
    print("4. Kỳ dùng nhiều điện nhất")
    print("5. Các kỳ vượt ngưỡng")
    print("6. Thoát")


def ask_range(days):
    """Có sẵn. Hỏi ngày đầu, ngày cuối; trả (first, last)."""
    first = check_int(input("Từ ngày: "), 1, days, "Ngày")
    return first, check_int(input("Đến ngày: "), 1, days, "Ngày")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>". Mảng cộng dồn dựng MỘT lần."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
