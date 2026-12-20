"""Chương trình menu dòng lệnh tìm tài xế gần nhất Ahamove. Chạy: python main.py"""
from tai_xe_gan import make_drivers, add_driver, nearest_v1, nearest_v2, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - TÀI XẾ GẦN NHẤT =====")
    print("1. Tìm k tài xế gần nhất")
    print("2. Thêm tài xế đang rảnh")
    print("3. Chọn giải pháp")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
