from quet_ve import make_show, scan, refund, arrived_line, not_arrived


def in_menu_chinh():
    print("===== LOTTE CINEMA - SOÁT VÉ =====")
    print("1. Quét vé")
    print("2. Hoàn vé")
    print("3. Thống kê suất chiếu")
    print("4. Thoát")


def thong_ke(show, scanned):
    """Menu phụ: đọc một lựa chọn thống kê rồi in kết quả."""
    print("1. Số khách đã vào")
    print("2. Vé chưa vào")
    lua_chon = input("Chọn thống kê (1-2): ").strip()

    if lua_chon == "1":
        print(arrived_line(show, scanned))
    elif lua_chon == "2":
        danh_sach = not_arrived(show, scanned)
        if danh_sach:
            print("Chưa vào: " + ", ".join(danh_sach))
        else:
            print("Chưa vào: không có")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    show = make_show()                    # Suất chiếu: {mã vé: ghế}
    scanned = set()                       # Vé đã quét trong suất này
    in_menu_chinh()
    while True:
        lua_chon = input("Chọn chức năng (1-4): ").strip()

        if lua_chon == "1":
            ma = input("Mã vé: ")
            try:
                ghe = scan(show, scanned, ma)
                print(f"Mời vào, ghế {ghe}.")
            except ValueError as loi:
                print(f"Lỗi: {loi}")

        elif lua_chon == "2":
            ma = input("Mã vé: ")
            try:
                ghe = refund(show, scanned, ma)
                print(f"Đã hoàn vé, ghế {ghe} được mở bán lại.")
            except ValueError as loi:
                print(f"Lỗi: {loi}")

        elif lua_chon == "3":
            thong_ke(show, scanned)

        elif lua_chon == "4":
            print(f"{arrived_line(show, scanned)}. Đóng cửa phòng chiếu!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")

        in_menu_chinh()


if __name__ == "__main__":
    main()