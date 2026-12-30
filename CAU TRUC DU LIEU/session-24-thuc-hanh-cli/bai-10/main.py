"""Chương trình menu dòng lệnh phản biện hàm chia nhóm do AI viết cho Vinschool. Chạy: python main.py"""
from chia_nhom import make_students, parse_number, ai_groups, groups_brute, groups, check_case, compare, shrink, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VINSCHOOL - PHẢN BIỆN HÀM CHIA NHÓM DO AI VIẾT =====")
    print("1. Xem danh sách lớp")
    print("2. Chia nhóm bằng hai bản")
    print("3. Đối chiếu bản AI với bản đối chứng")
    print("4. Đối chiếu bản của bạn với bản đối chứng")
    print("5. Thu nhỏ bộ lỗi đầu tiên của bản AI")
    print("6. Đo bản AI và bản của bạn")
    print("7. Thoát")


def ask_seed_rounds():
    """Có sẵn. Hỏi hạt giống và số bộ."""
    seed = parse_number(input("Hạt giống: "), 0, 9999, "Hạt giống")
    return seed, parse_number(input("Số bộ: "), 1, 5000, "Số bộ")


def show_compare(name, func):
    """Có sẵn. Đối chiếu func với bản đối chứng, in kết quả."""
    seed, rounds = ask_seed_rounds()
    wrong, changed, first = compare(func, groups_brute, seed, rounds)
    if first is None:
        print("Hạt giống %d: %s khớp cả %d bộ, không sửa dữ liệu" % (seed, name, rounds))
    else:
        print("Hạt giống %d: %s sai kết quả %d/%d bộ, sửa dữ liệu %d/%d bộ" % (seed, name, wrong, rounds, changed, rounds))
        print("Bộ lỗi đầu tiên: học sinh %s, nhóm %d người" % first)


def main():
    """Vòng lặp menu; bản AI luôn chạy trên bản sao của danh sách lớp; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
