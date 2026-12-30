"""Chương trình menu dòng lệnh phân tích bảng số đo của Viettel. Chạy: python main.py"""
from bang_do import make_rows, show_time, add_measure, ratios, average_ratio, guess, spread, predict


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL - BẢNG SỐ ĐO HÀM TRA CƯỚC =====")
    print("1. Xem bảng số đo")
    print("2. Thêm số đo")
    print("3. Kết luận độ phức tạp")
    print("4. Dự đoán thời gian")
    print("5. Xóa bảng để đo hàm khác")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
