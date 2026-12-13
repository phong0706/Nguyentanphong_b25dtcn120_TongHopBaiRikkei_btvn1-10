"""Chương trình menu cho nhân viên CellphoneS: đặt cọc trước điện thoại."""

from dat_coc import chuan_hoa_ma, make_list, to_text

MENU = (
    "1. Xem danh sách\n"
    "2. Khách đặt cọc\n"
    "3. Chèn khách ưu tiên\n"
    "4. Hủy suất theo vị trí\n"
    "5. Thoát"
)

MSG_MA_SAI = "Mã khách không hợp lệ, phải có dạng KH và số, ví dụ KH106."


def in_menu():
    """In menu chính."""
    print(MENU)


def doc_vi_tri(nhan):
    """Đọc một số nguyên từ người dùng. Trả về None nếu không phải số nguyên."""
    thô = input(nhan).strip()
    try:
        return int(thô)
    except ValueError:
        return None


def doc_ma(nhan):
    """Đọc mã khách. Trả về mã đã chuẩn hóa, hoặc None nếu sai dạng."""
    return chuan_hoa_ma(input(nhan))


def xem_danh_sach(ds):
    """Chức năng 1: xem toàn bộ hoặc một trang 3 khách."""
    print("1. Toàn bộ  2. Một trang 3 khách")
    cach = input("Chọn cách xem: ").strip()
    if cach == "1":
        print(to_text(ds.head))
        print(f"Tổng: {ds.dem()} khách")
    elif cach == "2":
        n = ds.dem()
        if n == 0:
            print("Danh sách trống, không có trang để xem.")
            return
        vi = doc_vi_tri("Từ vị trí: ")
        if vi is None or not 1 <= vi <= n:
            print(f"Vị trí không hợp lệ, phải từ 1 đến {n}.")
            return
        for stt, ma in ds.page(vi):
            print(f"{stt}. {ma}")
    else:
        print("Lựa chọn không hợp lệ.")


def dat_coc(ds):
    """Chức năng 2: khách đặt cọc, thêm vào cuối."""
    ma = doc_ma("Mã khách: ")
    if ma is None:
        print(MSG_MA_SAI)
    elif ds.tim_vi(ma) > 0:
        print(f"Mã {ma} đã có trong danh sách.")
    else:
        vi = ds.them_cuoi(ma)
        print(f"Đã nhận cọc của {ma}, vị trí {vi}.")


def chen_uu_tien(ds):
    """Chức năng 3: chèn khách ưu tiên vào vị trí 1 đến n+1."""
    ma = doc_ma("Mã khách: ")
    if ma is None:
        print(MSG_MA_SAI)
        return
    if ds.tim_vi(ma) > 0:
        print(f"Mã {ma} đã có trong danh sách.")
        return
    n = ds.dem()
    vi = doc_vi_tri(f"Vị trí chèn (1-{n + 1}): ")
    if vi is None or not 1 <= vi <= n + 1:
        print(f"Vị trí không hợp lệ, phải từ 1 đến {n + 1}.")
        return
    ds.chen_tai(vi, ma)
    print(f"Đã chèn ưu tiên {ma} vào vị trí {vi}.")


def huy_suat(ds):
    """Chức năng 4: hủy suất theo vị trí."""
    n = ds.dem()
    if n == 0:
        print("Danh sách trống, không có suất nào để hủy.")
        return
    vi = doc_vi_tri(f"Vị trí cần hủy (1-{n}): ")
    if vi is None or not 1 <= vi <= n:
        print(f"Vị trí không hợp lệ, phải từ 1 đến {n}.")
        return
    ma = ds.huy_tai(vi)
    print(f"Đã hủy suất {ma} ở vị trí {vi}.")


def main():
    """Vòng lặp menu. Lỗi ở một thao tác không làm chương trình dừng."""
    ds = make_list()
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    while True:
        in_menu()
        try:
            lua_chon = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            # Hết dữ liệu nhập thì thoát êm
            break

        try:
            if lua_chon == "1":
                xem_danh_sach(ds)
            elif lua_chon == "2":
                dat_coc(ds)
            elif lua_chon == "3":
                chen_uu_tien(ds)
            elif lua_chon == "4":
                huy_suat(ds)
            elif lua_chon == "5":
                print("Kết thúc chương trình.")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 5.")
        except Exception as loi:
            # Chặn lỗi bất ngờ để chương trình không dừng
            print(f"Có lỗi xảy ra: {loi}. Vui lòng thử lại.")

        print()


if __name__ == "__main__":
    main()