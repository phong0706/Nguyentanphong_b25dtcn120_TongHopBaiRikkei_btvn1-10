from don_thuoc import (
    make_orders,
    parse_ma,
    parse_tien,
    add_order,
    cancel_order,
    drop_cancelled,
    merge_duplicates,
    reverse_in_place,
)

MENU = """1. Xem danh sách đơn
2. Nhận đơn
3. Hủy đơn
4. Dọn danh sách
5. Thoát"""


def main():
    orders = make_orders()
    print("===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====")
    while True:
        print(MENU)
        lua_chon = input("Chọn chức năng (1-5): ").strip()

        if lua_chon == "1":
            for code, status, amount in orders:
                print(code, status, amount)

        elif lua_chon == "2":
            code = input("Mã đơn (PC + 4 chữ số): ")
            amount = input("Số tiền: ")
            try:
                ma = parse_ma(code)
                tien = parse_tien(amount)
                add_order(orders, ma, tien)
                print("Đã nhận đơn " + ma + ".")
            except ValueError as loi:
                print("Lỗi: " + str(loi))

        elif lua_chon == "3":
            code = input("Mã đơn: ")
            try:
                so_don = cancel_order(orders, code)
                print("Đã hủy " + str(so_don) + " đơn.")
            except ValueError as loi:
                print("Lỗi: " + str(loi))

        elif lua_chon == "4":
            print("1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự")
            thao_tac = input("Chọn thao tác: ").strip()
            if thao_tac == "1":
                k = drop_cancelled(orders)
                print("Đã bỏ " + str(k) + " đơn hủy. Còn " + str(len(orders)) + " đơn.")
            elif thao_tac == "2":
                k = merge_duplicates(orders)
                print("Đã gộp " + str(k) + " đơn trùng. Còn " + str(len(orders)) + " đơn.")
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