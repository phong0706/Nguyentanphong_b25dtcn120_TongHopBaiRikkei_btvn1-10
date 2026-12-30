"""Chương trình menu dòng lệnh ghép phụ kiện theo ngân sách FPT Shop. Chạy: python main.py"""
from ghep_phu_kien import make_catalog, money, check_amount, exact_pair, closest_pair, add_item


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FPT SHOP - GHÉP PHỤ KIỆN THEO NGÂN SÁCH =====")
    print("1. Xem danh mục")
    print("2. Ghép vừa đúng ngân sách")
    print("3. Ghép sát ngân sách nhất")
    print("4. Thêm phụ kiện")
    print("5. Thoát")


def label(pair):
    """Có sẵn. "FS201 Ốp lưng (150.000đ) + FS202 Sạc dự phòng (650.000đ)"."""
    return " + ".join("%s %s (%s)" % (code, name, money(price)) for price, code, name in pair)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
