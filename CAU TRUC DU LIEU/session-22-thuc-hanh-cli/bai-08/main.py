"""Chương trình menu dòng lệnh tìm kỳ dòng tiền thấp nhất Techcombank. Chạy: python main.py"""
from dong_tien import make_flows, check_days, choose, scan_many, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - KỲ DÒNG TIỀN THẤP NHẤT =====")
    print("1. Xem dòng tiền từng ngày")
    print("2. Chọn giải pháp")
    print("3. Tìm kỳ thấp nhất")
    print("4. Tìm cho nhiều độ dài kỳ")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def show_period(k, start, total):
    """Có sẵn. In một kỳ: "Kỳ 3 ngày: ngày 6 đến 8, dòng tiền ròng -41 triệu"."""
    print("Kỳ %d ngày: ngày %d đến %d, dòng tiền ròng %+d triệu" % (k, start, start + k - 1, total))


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
