from tim_ve import SearchV1, SearchV2, make_station, find_message, book_ticket, switch, benchmark


def in_menu_chinh():
    print("===== VEXERE - TÌM VÉ XE KHÁCH =====")
    print("1. Tìm chuyến còn chỗ")
    print("2. Giữ chỗ")
    print("3. Chọn giải pháp tìm kiếm")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def chon_giai_phap(station):
    """Menu phụ: đổi giải pháp, giữ nguyên chuyến và số chỗ."""
    print("1. Giải pháp 1 (duyệt mọi chuyến)")
    print("2. Giải pháp 2 (tra theo tuyến)")
    lua_chon = input("Chọn giải pháp (1-2): ").strip()
    if lua_chon == "1":
        switch(station, SearchV1)
        print("Đang dùng giải pháp 1.")
    elif lua_chon == "2":
        switch(station, SearchV2)
        print("Đang dùng giải pháp 2.")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    station = make_station(SearchV1)      # Mặc định dùng giải pháp 1
    in_menu_chinh()
    while True:
        lua_chon = input("Chọn chức năng (1-5): ").strip()

        if lua_chon == "1":
            diem_di = input("Điểm đi: ")
            diem_den = input("Điểm đến: ")
            print(find_message(station, diem_di, diem_den))

        elif lua_chon == "2":
            ma = input("Mã chuyến: ")
            so_ve = input("Số vé: ")
            try:
                ma_chuan, con_lai = book_ticket(station, ma, so_ve)
                print(f"Đã giữ chỗ trên {ma_chuan}. Còn {con_lai} chỗ.")
            except ValueError as loi:
                print(f"Lỗi: {loi}")

        elif lua_chon == "3":
            chon_giai_phap(station)

        elif lua_chon == "4":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for n, ms1, ms2 in benchmark():
                print(f"{n} | {ms1} | {ms2}")

        elif lua_chon == "5":
            print("Đã đóng quầy bán vé. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        in_menu_chinh()


if __name__ == "__main__":
    main()