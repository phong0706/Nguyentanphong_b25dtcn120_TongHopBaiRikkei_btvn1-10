# main.py - Chương trình menu. Chỉ phần này được dùng input() và print().
from don_thuoc import (make_orders, parse_ma, parse_tien, add_order,
                       cancel_order, drop_cancelled, merge_duplicates,
                       reverse_in_place)


def main():
    orders = make_orders()
    print("===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====")
    while True:
        print("1. Xem danh sách đơn")
        print("2. Nhận đơn")
        print("3. Hủy đơn")
        print("4. Dọn danh sách")
        print("5. Thoát")
        lua_chon = input("Chọn chức năng (1-5): ").strip()

        if lua_chon == "1":
            for don in orders:
                print(f"{don[0]} {don[1]} {don[2]}")

        elif lua_chon == "2":
            ma = input("Mã đơn (ví dụ PC1010): ")
            tien = input("Số tiền: ")
            try:
                ma_chuan = parse_ma(ma)
                add_order(orders, ma_chuan, parse_tien(tien))
                print(f"Đã nhận đơn {ma_chuan}.")
            except ValueError as e:
                print(e)

        elif lua_chon == "3":
            ma = input("Mã đơn: ")
            try:
                ma_chuan = parse_ma(ma)
                so = cancel_order(orders, ma_chuan)
                print(f"Đã hủy {so} đơn.")
            except ValueError as e:
                print(e)

        elif lua_chon == "4":
            print("1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự")
            thao_tac = input("Chọn thao tác: ").strip()
            if thao_tac == "1":
                k = drop_cancelled(orders)
                print(f"Đã bỏ {k} đơn hủy. Còn {len(orders)} đơn.")
            elif thao_tac == "2":
                k = merge_duplicates(orders)
                print(f"Đã gộp {k} đơn trùng. Còn {len(orders)} đơn.")
            elif thao_tac == "3":
                reverse_in_place(orders)
                print("Đã đảo thứ tự danh sách.")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.")

        elif lua_chon == "5":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()