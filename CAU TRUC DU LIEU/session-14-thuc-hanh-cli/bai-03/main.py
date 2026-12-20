"""Chương trình menu dòng lệnh đơn thuốc An Khang. Chạy: python main.py"""
from don_thuoc import make_book, add_order, orders_of, top_medicine, cancel_order


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AN KHANG - ĐƠN THUỐC =====")
    print("1. Tạo đơn")
    print("2. Tra cứu theo khách")
    print("3. Hủy đơn")
    print("4. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
