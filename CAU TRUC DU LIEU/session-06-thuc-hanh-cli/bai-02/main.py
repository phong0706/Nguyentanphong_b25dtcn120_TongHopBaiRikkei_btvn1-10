from ghe_cgv import make_sample_hall, render_hall, book, cancel, find_block

MENU = """1. Xem sơ đồ ghế
2. Đặt ghế
3. Hủy ghế
4. Tìm ghế ngồi cùng nhau
5. Thoát"""


def main():
    hall = make_sample_hall()
    print("===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    while True:
        print(MENU)
        lua_chon = input("Chọn chức năng (1-5): ").strip()

        if lua_chon == "1":
            print(render_hall(hall))

        elif lua_chon == "2":
            ghe = input("Ghế (ví dụ C5): ")
            try:
                ten = book(hall, ghe)
                print("Đã đặt ghế " + ten + ".")
            except ValueError as loi:
                print("Lỗi: " + str(loi))

        elif lua_chon == "3":
            ghe = input("Ghế (ví dụ C5): ")
            try:
                ten = cancel(hall, ghe)
                print("Đã hủy ghế " + ten + ".")
            except ValueError as loi:
                print("Lỗi: " + str(loi))

        elif lua_chon == "4":
            so_nguoi = input("Số người: ").strip()
            try:
                k = int(so_nguoi)
            except ValueError:
                k = 0  # nhập chữ hoặc để trống thì coi như sai
            if k < 1 or k > 10:
                print("Lỗi: Số người phải là số nguyên từ 1 đến 10")
                continue
            goi_y = find_block(hall, k)
            if goi_y is None:
                print("Không còn đủ ghế liền nhau")
            else:
                dau, cuoi = goi_y
                print("Gợi ý: " + dau + " đến " + cuoi)

        elif lua_chon == "5":
            print("Chúc quý khách xem phim vui vẻ!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()