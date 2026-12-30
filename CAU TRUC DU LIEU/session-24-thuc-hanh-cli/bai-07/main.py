"""Chương trình menu dòng lệnh đếm ngày kỷ lục lượng sạc VinFast. Chạy: python main.py"""
from ngay_ky_luc import make_energy, parse_number, records_v1, records_v2, choose, add_day, compare, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VINFAST - NGÀY KỶ LỤC LƯỢNG SẠC =====")
    print("1. Xem lượng sạc từng ngày")
    print("2. Chọn giải pháp")
    print("3. Tìm các ngày kỷ lục")
    print("4. Thêm ngày mới")
    print("5. Đối chiếu hai giải pháp")
    print("6. Đo so sánh hai giải pháp")
    print("7. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
