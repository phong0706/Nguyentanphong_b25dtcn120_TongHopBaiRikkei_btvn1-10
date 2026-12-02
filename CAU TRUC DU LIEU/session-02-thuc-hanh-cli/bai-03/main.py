from check_in import (
    baggage_stats,
    check_in,
    early_stop_search,
    linear_search,
    make_passengers,
)


def print_main_menu():
    """Hiển thị menu chính của quầy check-in Vietjet VJ123."""
    print("===== VIETJET VJ123 - QUẦY CHECK-IN =====")
    print("1. Xem danh sách hành khách")
    print("2. Check-in hành khách")
    print("3. Tra cứu mã đặt chỗ")
    print("4. Thống kê hành lý")
    print("5. Thoát")


def parse_positive_int(raw_text, error_message):
    """Chuyển chuỗi nhập thành số nguyên dương (> 0), ném ValueError nếu sai."""
    cleaned = raw_text.strip()
    if not cleaned or not cleaned.isdigit() or not cleaned.isascii():
        raise ValueError(error_message)
    value = int(cleaned)
    if value <= 0:
        raise ValueError(error_message)
    return value


def parse_baggage_int(raw_text):
    """Chuyển chuỗi nhập hành lý sang số nguyên để check_in kiểm tra khoảng 0..40."""
    cleaned = raw_text.strip()
    if not cleaned:
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40")
    if cleaned.startswith("-"):
        if len(cleaned) == 1 or not cleaned[1:].isdigit():
            raise ValueError("Hành lý phải là số nguyên từ 0 đến 40")
        return int(cleaned)
    if not cleaned.isdigit() or not cleaned.isascii():
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40")
    return int(cleaned)


def print_passenger_list(passenger_slice):
    """In danh sách hành khách kèm số thứ tự từ 1."""
    for index, passenger in enumerate(passenger_slice, start=1):
        print(f"{index}. {passenger[0]} | {passenger[1]} | {passenger[2]} kg")


def handle_view_passengers(passengers):
    """Xử lý chức năng 1: Xem toàn bộ, k người đầu hoặc k người cuối."""
    print("1. Toàn bộ  2. k người đầu  3. k người cuối")
    sub_choice = input("Chọn cách xem: ").strip()

    if sub_choice == "1":
        print_passenger_list(passengers)
        print(f"Tổng: {len(passengers)} hành khách")
    elif sub_choice in ("2", "3"):
        raw_k = input("Số hành khách: ")
        try:
            k = parse_positive_int(
                raw_k, "Số hành khách phải là số nguyên dương"
            )
            if sub_choice == "2":
                selected = passengers[:k]
            else:
                selected = passengers[-k:]
            print_passenger_list(selected)
        except ValueError as err:
            print(f"Lỗi: {err}")
    else:
        print("Lựa chọn không hợp lệ.")


def handle_check_in(passengers):
    """Xử lý chức năng 2: Nhập thông tin và check-in hành khách mới."""
    raw_code = input("Mã đặt chỗ: ")
    full_name = input("Họ tên: ")
    raw_baggage = input("Hành lý ký gửi (kg): ")

    try:
        baggage_kg = parse_baggage_int(raw_baggage)
        position = check_in(passengers, raw_code, full_name, baggage_kg)
        normalized_code = raw_code.strip().upper()
        print(
            f"Đã check-in {normalized_code} ở vị trí {position}/{len(passengers)}."
        )
    except ValueError as err:
        print(f"Lỗi: {err}")


def handle_search_booking(passengers):
    """Xử lý chức năng 3: Tra cứu mã đặt chỗ theo 2 cách tìm."""
    print("1. Tìm tuần tự  2. Tìm có dừng sớm")
    sub_choice = input("Chọn cách tìm: ").strip()

    if sub_choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    raw_code = input("Mã đặt chỗ: ")
    normalized_code = raw_code.strip().upper()

    if sub_choice == "1":
        matched, comparisons = linear_search(passengers, raw_code)
        prefix = "Tìm tuần tự"
    else:
        matched, comparisons = early_stop_search(passengers, raw_code)
        prefix = "Tìm có dừng sớm"

    if matched is not None:
        print(
            f"{prefix}: {matched[0]} | {matched[1]} | {matched[2]} kg "
            f"(so sánh {comparisons} mã)."
        )
    else:
        print(f"{prefix}: không có {normalized_code} (so sánh {comparisons} mã).")


def handle_baggage_stats(passengers):
    """Xử lý chức năng 4: Thống kê tổng kg và số hành khách vượt 20 kg."""
    total_kg, overweight_count = baggage_stats(passengers)
    print(
        f"Tổng hành lý: {total_kg} kg | "
        f"Số hành khách vượt 20 kg: {overweight_count} người."
    )


def main():
    """Vòng lặp chính điều khiển chương trình quầy check-in."""
    passengers = make_passengers()

    while True:
        print_main_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            handle_view_passengers(passengers)
        elif choice == "2":
            handle_check_in(passengers)
        elif choice == "3":
            handle_search_booking(passengers)
        elif choice == "4":
            handle_baggage_stats(passengers)
        elif choice == "5":
            print("Đóng quầy check-in. Chúc chuyến bay tốt đẹp!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        print()


if __name__ == "__main__":
    main()