"""Chương trình menu dòng lệnh báo cáo giao dịch VPBank. Chạy: python main.py"""
from bao_cao_giao_dich import make_transactions, report_fast, add_transaction, parse_k, benchmark

SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VPBANK - BÁO CÁO GIAO DỊCH =====")
    print("1. Xem số giao dịch")
    print("2. Thêm giao dịch")
    print("3. Báo cáo khách giao dịch nhiều lần")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
