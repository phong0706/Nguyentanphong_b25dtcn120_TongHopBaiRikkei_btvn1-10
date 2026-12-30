"""Chương trình menu dòng lệnh kiểm tra nhóm biên của bảng test Pharmacity. Chạy: python main.py"""
from nhom_bien import GROUPS, make_cases, parse_case, groups_of, missing_groups, remove_case


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PHARMACITY - NHÓM BIÊN CỦA BẢNG TEST =====")
    print("1. Xem bảng test")
    print("2. Thêm dòng test")
    print("3. Xem nhóm biên còn thiếu")
    print("4. Xóa dòng test")
    print("5. Thoát")


def label(values, target):
    """Có sẵn. "[12, 25, 25, 40] tìm 25 | trùng nhau"; dòng không thuộc nhóm biên nào ghi "thường"."""
    return "%s tìm %d | %s" % (values, target, ", ".join(groups_of(values, target)) or "thường")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
