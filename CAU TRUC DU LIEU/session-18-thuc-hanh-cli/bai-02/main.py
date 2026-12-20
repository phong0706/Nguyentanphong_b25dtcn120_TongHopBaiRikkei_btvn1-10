"""Chương trình menu dòng lệnh bảng giá khuyến mãi Co.opmart. Chạy: python main.py"""
from khuyen_mai import make_items, add_item, update_price, merge_sort_items, cheapest


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CO.OPMART - KHUYẾN MÃI CUỐI TUẦN =====")
    print("1. Xem bảng giá (thấp đến cao)")
    print("2. Thêm sản phẩm")
    print("3. Đổi giá")
    print("4. Xem k sản phẩm rẻ nhất")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. Sữa tươi 1L - 32000 đ"."""
    for k, (name, price) in enumerate(rows, 1):
        print("%d. %s - %d đ" % (k, name, price))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
