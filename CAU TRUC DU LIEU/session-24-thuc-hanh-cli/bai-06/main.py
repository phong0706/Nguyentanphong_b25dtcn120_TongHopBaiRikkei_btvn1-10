"""Chương trình menu dòng lệnh đếm bước tìm giá vé Traveloka. Chạy: python main.py"""
from dem_buoc import make_prices, parse_price, linear_steps, binary_steps, parse_sizes, step_table


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TRAVELOKA - ĐẾM BƯỚC TÌM GIÁ VÉ =====")
    print("1. Xem danh sách giá")
    print("2. Tìm một giá vé")
    print("3. Bảng số bước ở trường hợp xấu nhất")
    print("4. Thoát")


def place(index):
    """Có sẵn. Vị trí in ra cho người dùng: đếm từ 1; -1 thành "không có"."""
    return "không có" if index == -1 else "vị trí %d" % (index + 1)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
