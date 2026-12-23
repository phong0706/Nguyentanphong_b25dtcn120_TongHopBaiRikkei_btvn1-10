"""Chương trình menu dòng lệnh thứ tự lên máy bay Vietjet Air. Chạy: python main.py"""
from len_may_bay import make_passengers, check_in, boarding_order, board


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def main():
    """Vòng lặp menu; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    passengers = make_passengers()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
            if choice == "1":
                order = boarding_order(passengers)
                if not order:
                    print("Không còn khách chờ")
                for number, (ticket, group, seat) in enumerate(order, start=1):
                    print(f"{number}. {ticket} | {group} | ghế {seat}")
            elif choice == "2":
                ticket = input("Mã vé: ")
                group = input("Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
                seat = input("Ghế: ")
                print(f"Đã check-in {check_in(passengers, ticket, group, seat)}")
            elif choice == "3":
                if not passengers:
                    print("Không còn khách chờ")
                    continue
                tickets = board(passengers, input("Số khách mời: "))
                print(f"Mời lên máy bay: {', '.join(tickets)}")
            elif choice == "4":
                print(f"Còn {len(passengers)} khách chờ. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except (EOFError, KeyboardInterrupt):
            print()
            break


if __name__ == "__main__":
    main()