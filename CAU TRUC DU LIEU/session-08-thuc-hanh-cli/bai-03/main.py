"""Chương trình CLI quản lý danh sách khách đặt cọc tại CellphoneS."""

import sys

from dat_coc import (
    cancel_at,
    deposit,
    make_list,
    page,
    prioritize,
    validate_code,
)


def print_menu():
    """Hiển thị menu chính của chương trình."""
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def parse_position(raw_value, max_pos):
    """Chuyển đổi và kiểm tra vị trí số nguyên trong đoạn [1, max_pos]."""
    try:
        pos = int(raw_value.strip())
    except ValueError:
        print(f"Vị trí phải là số nguyên từ 1 đến {max_pos}.")
        return None

    if pos < 1 or pos > max_pos:
        print(f"Vị trí phải từ 1 đến {max_pos}.")
        return None

    return pos


def handle_view_list(preorder_list):
    """Chức năng 1: Xem toàn bộ hoặc xem một trang 3 khách."""
    print("1. Toàn bộ  2. Một trang 3 khách")
    sub_choice = input("Chọn cách xem: ").strip()

    if sub_choice == "1":
        print(preorder_list.to_text())
        print(f"Tổng: {preorder_list.count()} khách")
    elif sub_choice == "2":
        total = preorder_list.count()
        if total == 0:
            print("Danh sách đặt cọc đang trống.")
            return

        raw_start = input("Từ vị trí: ")
        start = parse_position(raw_start, total)
        if start is None:
            return

        for pos, code in page(preorder_list, start, 3):
            print(f"{pos}. {code}")
    else:
        print("Lựa chọn không hợp lệ.")


def handle_deposit(preorder_list):
    """Chức năng 2: Khách đặt cọc mới (thêm cuối)."""
    raw_code = input("Mã khách: ")
    try:
        code, pos = deposit(preorder_list, raw_code)
        print(f"Đã nhận cọc của {code}, vị trí {pos}.")
    except ValueError as err:
        print(f"{err}.")


def handle_prioritize(preorder_list):
    """Chức năng 3: Chèn khách ưu tiên (kiểm tra mã trước vị trí)."""
    raw_code = input("Mã khách: ")
    try:
        code = validate_code(raw_code)
        if preorder_list.contains(code):
            print(f"Khách {code} đã có trong danh sách.")
            return
    except ValueError as err:
        print(f"{err}.")
        return

    max_pos = preorder_list.count() + 1
    raw_pos = input(f"Vị trí chèn (1-{max_pos}): ")
    pos = parse_position(raw_pos, max_pos)
    if pos is None:
        return

    prioritize(preorder_list, code, pos)
    print(f"Đã chèn {code} vào vị trí {pos}.")


def handle_cancel_slot(preorder_list):
    """Chức năng 4: Hủy suất đặt cọc theo vị trí."""
    total = preorder_list.count()
    if total == 0:
        print("Danh sách đặt cọc đang trống.")
        return

    raw_pos = input(f"Vị trí hủy (1-{total}): ")
    pos = parse_position(raw_pos, total)
    if pos is None:
        return

    removed_code = cancel_at(preorder_list, pos)
    print(f"Đã hủy suất của {removed_code} tại vị trí {pos}.")


def main():
    """Vòng lặp chính của chương trình CellphoneS Pre-order CLI."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    preorder_list = make_list()

    while True:
        print_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            handle_view_list(preorder_list)
        elif choice == "2":
            handle_deposit(preorder_list)
        elif choice == "3":
            handle_prioritize(preorder_list)
        elif choice == "4":
            handle_cancel_slot(preorder_list)
        elif choice == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ.")

        print()


if __name__ == "__main__":
    main()