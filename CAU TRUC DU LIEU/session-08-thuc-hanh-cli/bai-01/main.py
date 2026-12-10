"""Chương trình CLI quản lý hàng chờ nhận hàng tại bưu cục Viettel Post."""

import sys

from hang_cho import (
    call_next,
    leave,
    make_line,
    position,
    take_ticket,
    validate_ticket,
)


def print_menu():
    """Hiển thị menu chính của chương trình."""
    print("===== VIETTEL POST - HÀNG CHỜ NHẬN HÀNG =====")
    print("1. Xem hàng chờ")
    print("2. Lấy số")
    print("3. Gọi khách tiếp theo")
    print("4. Tra vị trí")
    print("5. Khách bỏ về")
    print("6. Thoát")


def handle_view_line(line):
    """Chức năng 1: Xem hàng chờ."""
    print(line.to_text())
    print(f"Đang chờ: {line.count()} khách")


def handle_take_ticket(line):
    """Chức năng 2: Lấy số mới."""
    ticket = take_ticket(line)
    ahead_count = line.count() - 1
    print(f"Đã cấp số {ticket}. Phía trước có {ahead_count} khách.")


def handle_call_next(line):
    """Chức năng 3: Gọi khách tiếp theo."""
    ticket = call_next(line)
    if ticket is None:
        print("Không còn khách trong hàng chờ.")
    else:
        print(f"Mời khách số {ticket} đến quầy.")


def handle_position(line):
    """Chức năng 4: Tra vị trí khách trong hàng."""
    raw_input = input("Số thứ tự: ")
    try:
        ticket = validate_ticket(raw_input)
        pos = position(line, ticket)
    except ValueError as err:
        print(err)
        return

    if pos is None:
        print(f"Không tìm thấy khách số {ticket} trong hàng chờ.")
    else:
        ahead_count = pos - 1
        print(f"{ticket} đang ở vị trí {pos}, còn {ahead_count} khách phía trước.")


def handle_leave(line):
    """Chức năng 5: Khách bỏ về."""
    raw_input = input("Số thứ tự: ")
    try:
        ticket = validate_ticket(raw_input)
        removed = leave(line, ticket)
    except ValueError as err:
        print(err)
        return

    if removed:
        print(f"Khách số {ticket} đã rời khỏi hàng chờ.")
    else:
        print(f"Không tìm thấy khách số {ticket} trong hàng chờ.")


def main():
    """Vòng lặp chính của chương trình Viettel Post Waiting Line CLI."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    line = make_line()

    while True:
        print_menu()
        try:
            choice = input("Chọn chức năng (1-6): ").strip()
        except EOFError:
            break

        if choice == "1":
            handle_view_line(line)
        elif choice == "2":
            handle_take_ticket(line)
        elif choice == "3":
            handle_call_next(line)
        elif choice == "4":
            handle_position(line)
        elif choice == "5":
            handle_leave(line)
        elif choice == "6":
            print("Đã thoát chương trình. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 6.")

        print()


if __name__ == "__main__":
    main()