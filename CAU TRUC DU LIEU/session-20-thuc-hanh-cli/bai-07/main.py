"""Chương trình menu dòng lệnh ghép vé khứ hồi Bamboo Airways. Chạy: python main.py"""
from ve_khu_hoi import make_flights, money, check_budget, choose, many_budgets, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BAMBOO AIRWAYS - VÉ KHỨ HỒI TRONG NGÂN SÁCH =====")
    print("1. Xem chuyến bay")
    print("2. Chọn giải pháp")
    print("3. Tìm cặp vé cho một ngân sách")
    print("4. Tìm cho nhiều ngân sách")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def show_pair(budget, pair):
    """Có sẵn. In kết quả cho một ngân sách."""
    if pair is None:
        print("%s: không có cặp vé nào" % money(budget))
    else:
        print("%s: %s + %s = %s" % (money(budget), pair[0], pair[1], money(pair[2])))


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
