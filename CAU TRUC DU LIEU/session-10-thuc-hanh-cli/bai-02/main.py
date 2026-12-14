"""Chương trình menu của tổng đài Mobifone."""
from tong_dai import make_queue, incoming, answer

MENU = """===== MOBIFONE - TỔNG ĐÀI 9090 =====
1. Xem hàng chờ
2. Có cuộc gọi đến
3. Nhận cuộc gọi
4. Xem cuộc gọi tiếp theo
5. Thoát"""


def show_queue(q):
    """In toàn bộ hàng chờ từ đầu đến cuối, kèm số lượng đang chờ."""
    if q.is_empty():
        print("Hàng chờ trống.")
    node = q.head
    index = 1
    while node is not None:
        code, number = node.value
        print(f"{index}. {code} | {number}")
        node = node.next
        index += 1
    print(f"Đang chờ: {q.size()} cuộc gọi")


def main():
    q = make_queue()
    while True:
        print(MENU)
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            show_queue(q)
        elif choice == "2":
            number = input("Số điện thoại: ")
            try:
                code, number = incoming(q, number)
                print(f"Đã xếp {code} ({number}), vị trí {q.size()}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                code, number = answer(q)
                print(f"Đang nghe {code} ({number}).")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            if q.is_empty():
                print("Không có cuộc gọi đang chờ.")
            else:
                code, number = q.peek()
                print(f"Tiếp theo: {code} ({number})")
        elif choice == "5":
            print("Tổng đài kết thúc ca trực. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()