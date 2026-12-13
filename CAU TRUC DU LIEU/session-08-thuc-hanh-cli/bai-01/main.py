"""Chương trình menu cho nhân viên bưu cục Viettel Post."""

from hang_cho import chuan_hoa_ma, make_line, to_text

MENU = (
    "1. Xem hàng chờ\n"
    "2. Lấy số\n"
    "3. Gọi khách tiếp theo\n"
    "4. Tra vị trí\n"
    "5. Khách bỏ về\n"
    "6. Thoát"
)


def in_menu():
    """In menu chính."""
    print(MENU)


def doc_ma_so(nhan):
    """Hỏi nhân viên nhập số thứ tự. Trả về mã đã chuẩn hóa, hoặc None nếu sai dạng."""
    return chuan_hoa_ma(input(nhan))


def main():
    """Vòng lặp menu. Lỗi ở một thao tác không làm chương trình dừng."""
    line = make_line()
    print("===== VIETTEL POST - HÀNG CHỜ NHẬN HÀNG =====")
    while True:
        in_menu()
        try:
            lua_chon = input("Chọn chức năng (1-6): ").strip()
        except EOFError:
            # Hết dữ liệu nhập thì thoát êm
            break

        try:
            if lua_chon == "1":
                print(to_text(line.head))
                print(f"Đang chờ: {line.dem()} khách")

            elif lua_chon == "2":
                so_truoc = line.dem()          # đếm trước khi cấp, để báo số khách phía trước
                ma_so = line.lay_so()
                print(f"Đã cấp số {ma_so}. Phía trước có {so_truoc} khách.")

            elif lua_chon == "3":
                try:
                    ma_so = line.remove_first()
                    print(f"Mời khách số {ma_so} đến quầy.")
                except IndexError:
                    print("Không còn khách trong hàng chờ.")

            elif lua_chon == "4":
                ma_so = doc_ma_so("Số thứ tự: ")
                if ma_so is None:
                    print("Số thứ tự không hợp lệ, phải có dạng VP và số, ví dụ VP003.")
                else:
                    vi = line.vi_tri(ma_so)
                    if vi == 0:
                        print(f"{ma_so} không có trong hàng chờ.")
                    else:
                        print(f"{ma_so} đang ở vị trí {vi}, còn {vi - 1} khách phía trước.")

            elif lua_chon == "5":
                ma_so = doc_ma_so("Số thứ tự: ")
                if ma_so is None:
                    print("Số thứ tự không hợp lệ, phải có dạng VP và số, ví dụ VP003.")
                elif line.remove(ma_so):
                    print(f"Đã xóa {ma_so} khỏi hàng chờ.")
                else:
                    print(f"{ma_so} không có trong hàng chờ.")

            elif lua_chon == "6":
                print("Kết thúc chương trình.")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 6.")

        except Exception as loi:
            # Chặn lỗi bất ngờ để chương trình không dừng
            print(f"Có lỗi xảy ra: {loi}. Vui lòng thử lại.")

        print()


if __name__ == "__main__":
    main()