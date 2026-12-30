"""Chương trình menu dòng lệnh đối chiếu hai lời giải ở kho J&T Express. Chạy: python main.py"""
from doi_chieu_lo import second_brute, second_fast, second_new, parse_weights, parse_number, compare

MAX_SIZE = 6


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== J&T EXPRESS - ĐỐI CHIẾU LỜI GIẢI =====")
    print("1. Chạy thử một lô")
    print("2. Đối chiếu bản nhanh với bản vét cạn")
    print("3. Đối chiếu bản viết lại với bản vét cạn")
    print("4. Đổi khối lượng lớn nhất khi sinh lô")
    print("5. Thoát")


def show_compare(name, func, max_value):
    """Có sẵn. Hỏi hạt giống và số lô, chạy compare, in kết quả."""
    seed = parse_number(input("Hạt giống: "), 0, 9999, "Hạt giống")
    rounds = parse_number(input("Số lô: "), 1, 5000, "Số lô")
    wrong, index, case = compare(func, second_brute, seed, rounds, MAX_SIZE, max_value)
    head = "Hạt giống %d, %d lô, khối lượng 1 đến %d" % (seed, rounds, max_value)
    if wrong == 0:
        print("%s: %s khớp cả %d lô" % (head, name, rounds))
    else:
        print("%s: %s sai %d lô, lô sai đầu tiên là lô %d: %s" % (head, name, wrong, index, case))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
