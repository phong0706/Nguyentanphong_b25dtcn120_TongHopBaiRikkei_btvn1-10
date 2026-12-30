"""Chương trình menu dòng lệnh báo cáo sản lượng Vinamilk. Chạy: python main.py"""
from san_luong import make_output, parse_requests, fast_report, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VINAMILK - BÁO CÁO SẢN LƯỢNG THEO NGÀY =====")
    print("1. Xem sản lượng từng ngày")
    print("2. Chạy loạt yêu cầu")
    print("3. Đo bản cũ và bản mới")
    print("4. Thoát")


def show_result(request, result):
    """Có sẵn. In kết quả của một yêu cầu."""
    if request[0] == "T":
        print("Ngày %d đến %d: %d nghìn hộp" % (request[1], request[2], result))
    else:
        print("Kỳ %d ngày cao nhất: ngày %d đến %d, %d nghìn hộp" % (request[1], result[0], result[0] + request[1] - 1, result[1]))


def main():
    """Vòng lặp menu dùng fast_report; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
