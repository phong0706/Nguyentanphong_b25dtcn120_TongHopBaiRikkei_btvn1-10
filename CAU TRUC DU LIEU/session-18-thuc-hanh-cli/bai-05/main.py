"""Chương trình menu dòng lệnh bộ lọc sắp xếp Tiki. Chạy: python main.py"""
from bo_loc import ALLOWED, make_products, parse_criteria, sort_products, add_product


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TIKI - SẮP XẾP KẾT QUẢ TÌM KIẾM =====")
    print("1. Xem sản phẩm (thứ tự đăng bán)")
    print("2. Sắp xếp theo tiêu chí")
    print("3. Đăng bán sản phẩm")
    print("4. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. TK03 | Bình giữ nhiệt Lock&Lock | 350k | 4.6 sao | 3500 đã bán"."""
    for k, (code, name, price, rating, sold) in enumerate(rows, 1):
        print("%d. %s | %s | %dk | %.1f sao | %d đã bán" % (k, code, name, price, rating, sold))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
