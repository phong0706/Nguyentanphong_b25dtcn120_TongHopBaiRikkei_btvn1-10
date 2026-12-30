"""Chương trình menu dòng lệnh gợi ý combo quà tặng Con Cưng. Chạy: python main.py"""
from combo_qua import make_items, check_budget, build_index, fast_combo, add_item, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CON CƯNG - COMBO QUÀ VỪA ĐÚNG NGÂN SÁCH =====")
    print("1. Xem món quà")
    print("2. Gợi ý combo")
    print("3. Thêm món quà")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def show_combo(items, budget, pair):
    """Có sẵn. In kết quả cho một ngân sách."""
    if pair is None:
        print("Ngân sách %d: không có combo" % budget)
    else:
        a, b = items[pair[0]], items[pair[1]]
        print("Ngân sách %d: %s %s (%d) + %s %s (%d)" % (budget, a[0], a[1], a[2], b[0], b[1], b[2]))


def main():
    """Vòng lặp menu dùng bản mới; chỉ mục dựng MỘT lần khi bắt đầu và được cập nhật khi thêm món; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
