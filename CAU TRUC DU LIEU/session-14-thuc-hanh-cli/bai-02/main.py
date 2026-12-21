from ban_hang import make_menu, sell, shift_report, best_sellers, dinh_dang_tien


def in_menu_chinh():
    print("===== PHÚC LONG - QUẦY BÁN =====")
    print("1. Xem thực đơn")
    print("2. Bán món")
    print("3. Thống kê ca")
    print("4. Món bán chạy nhất")
    print("5. Thoát")


def main():
    menu = make_menu()
    sales = {}                            # Đếm ngay khi bán, bắt đầu rỗng mỗi ca
    in_menu_chinh()
    while True:
        lua_chon = input("Chọn chức năng (1-5): ").strip()

        if lua_chon == "1":
            for ma, (ten, gia) in menu.items():
                print(f"{ma} | {ten} | {dinh_dang_tien(gia)}")

        elif lua_chon == "2":
            ma = input("Mã món: ")
            so_ly = input("Số ly: ")
            try:
                ten, tong = sell(menu, sales, ma, so_ly)
                print(f"Đã bán {ten}. Trong ca: {tong} ly")
            except ValueError as loi:
                print(f"Lỗi: {loi}")

        elif lua_chon == "3":
            for dong in shift_report(menu, sales):
                print(dong)

        elif lua_chon == "4":
            try:
                ten_list, so_ly_max = best_sellers(menu, sales)
                print(f"Bán chạy nhất: {', '.join(ten_list)} ({so_ly_max} ly)")
            except ValueError as loi:
                print(f"Lỗi: {loi}")

        elif lua_chon == "5":
            print("Đã chốt ca. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        in_menu_chinh()


if __name__ == "__main__":
    main()