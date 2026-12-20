"""Chương trình menu dòng lệnh bảng giá Bách Hóa Xanh. Chạy: python main.py"""
from bang_gia import make_items, add_item, update_price, sort_by_price, cheapest


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BÁCH HÓA XANH - BẢNG GIÁ RAU CỦ =====")
    print("1. Xem bảng giá (thấp đến cao)")
    print("2. Thêm mặt hàng")
    print("3. Đổi giá")
    print("4. Xem k món rẻ nhất")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. Hành lá - 8000 đ/kg"."""
    for k, (name, price) in enumerate(rows, 1):
        print("%d. %s - %d đ/kg" % (k, name, price))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
