"""Chương trình menu bảng giá rau củ."""
import bang_gia

MENU = """===== BÁCH HÓA XANH - BẢNG GIÁ RAU CỦ =====
1. Xem bảng giá (thấp đến cao)
2. Thêm mặt hàng
3. Đổi giá
4. Xem k món rẻ nhất
5. Thoát"""


def show_board(board):
    for number, (name, price) in enumerate(board, start=1):
        print(f"{number}. {name} - {price} đ/kg")


def main():
    items = bang_gia.make_items()
    while True:
        print(MENU)
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                show_board(bang_gia.sorted_board(items))
            elif choice == "2":
                name = input("Tên mặt hàng: ")
                price_text = input("Giá (đồng/kg): ")
                print(f"Đã thêm {bang_gia.add_item(items, name, price_text)}")
            elif choice == "3":
                name = input("Tên mặt hàng: ")
                price_text = input("Giá (đồng/kg): ")
                print(f"Đã đổi giá {bang_gia.change_price(items, name, price_text)}")
            elif choice == "4":
                k_text = input(f"Số món (1-{len(items)}): ")
                show_board(bang_gia.cheapest(items, k_text))
            elif choice == "5":
                print(f"Số mặt hàng: {len(items)}")
                break
            else:
                print("Lỗi: Chức năng phải từ 1 đến 5")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except (EOFError, KeyboardInterrupt):
            print()
            break
        print()


if __name__ == "__main__":
    main()