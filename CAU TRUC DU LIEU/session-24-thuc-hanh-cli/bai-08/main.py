"""Chương trình menu dòng lệnh tìm thời lượng xem phổ biến nhất trên VieON. Chạy: python main.py"""
from muc_pho_bien import make_minutes, parse_number, choose, property_check, benchmark

NAMES = {"1": "giải pháp 1", "2": "giải pháp 2", "3": "bản nháp"}


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIEON - THỜI LƯỢNG XEM PHỔ BIẾN NHẤT =====")
    print("1. Xem các lượt xem")
    print("2. Chọn giải pháp")
    print("3. Tìm thời lượng phổ biến nhất")
    print("4. Thêm lượt xem")
    print("5. Kiểm chứng theo tính chất")
    print("6. Đo so sánh hai giải pháp")
    print("7. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
