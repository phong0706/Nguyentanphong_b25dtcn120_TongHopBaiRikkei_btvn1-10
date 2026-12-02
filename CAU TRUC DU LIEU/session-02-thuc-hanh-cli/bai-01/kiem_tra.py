from don_hang import (
    add_order,
    calc_total_cod,
    count_by_district,
    find_order,
    format_currency,
    make_orders,
)


def print_menu():
    """In danh sách lựa chọn menu chính."""
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def handle_view_orders(orders):
    """Xử lý chức năng 1: Hiển thị danh sách đơn và tổng tiền thu hộ."""
    for index, order in enumerate(orders, start=1):
        formatted_money = format_currency(order[3])
        print(f"{index}. {order[0]} | {order[1]} | {order[2]} | {formatted_money}")

    total_cod = calc_total_cod(orders)
    print(f"Tổng: {len(orders)} đơn, thu hộ {format_currency(total_cod)}")


def parse_non_negative_int(raw_input):
    """
    Chuyển chuỗi nhập từ bàn phím sang số nguyên không âm.
    Ném ValueError nếu là số thực, số âm hoặc ký tự chữ.
    """
    cleaned = raw_input.strip()
    if not cleaned or not cleaned.isdigit():
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")
    return int(cleaned)


def handle_add_order(orders):
    """Xử lý chức năng 2: Nhập liệu và thêm đơn mới vào danh sách."""
    order_code = input("Nhập mã đơn: ")
    recipient = input("Nhập người nhận: ")
    district = input("Nhập quận: ")
    raw_cod = input("Nhập tiền thu hộ: ")

    try:
        cod_amount = parse_non_negative_int(raw_cod)
        created_order = add_order(orders, order_code, recipient, district, cod_amount)
        print(f"Đã thêm đơn {created_order[0]}. Hiện có {len(orders)} đơn.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def handle_find_order(orders):
    """Xử lý chức năng 3: Tra cứu đơn theo mã và in số lần so sánh."""
    raw_code = input("Nhập mã đơn: ")
    normalized_code = raw_code.strip().upper()
    matched_order, comparisons = find_order(orders, raw_code)

    if matched_order is not None:
        formatted_money = format_currency(matched_order[3])
        print(
            f"Tìm thấy: {matched_order[0]} | {matched_order[1]} | "
            f"{matched_order[2]} | {formatted_money} (đã so sánh {comparisons} mã)."
        )
    else:
        print(f"Không tìm thấy đơn {normalized_code} (đã so sánh {comparisons} mã).")


def handle_count_by_district(orders):
    """Xử lý chức năng 4: Đếm số đơn theo quận."""
    raw_district = input("Nhập tên quận: ")
    cleaned_district = raw_district.strip()
    total_count = count_by_district(orders, cleaned_district)
    print(f"Quận {cleaned_district} có {total_count} đơn.")


def main():
    """Vòng lặp chính điều khiển chương trình CLI."""
    orders = make_orders()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            handle_view_orders(orders)
        elif choice == "2":
            handle_add_order(orders)
        elif choice == "3":
            handle_find_order(orders)
        elif choice == "4":
            handle_count_by_district(orders)
        elif choice == "5":
            print("Đã lưu ca làm việc. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        print()


if __name__ == "__main__":
    main()