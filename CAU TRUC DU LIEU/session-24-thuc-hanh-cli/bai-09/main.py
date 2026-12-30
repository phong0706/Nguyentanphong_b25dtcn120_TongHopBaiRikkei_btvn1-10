"""Chương trình menu dòng lệnh xếp hạng tài xế Lalamove. Chạy: python main.py"""
from xep_hang_tai_xe import make_drivers, parse_number, slow_ranks, fast_ranks, ranking, add_driver, compare, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LALAMOVE - XẾP HẠNG TÀI XẾ THEO SỐ CHUYẾN =====")
    print("1. Xem bảng xếp hạng")
    print("2. Thêm tài xế")
    print("3. Đối chiếu bản cũ và bản mới")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu dùng bản mới; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
