from tich_diem import (
    add_bill,
    count_big,
    format_vnd,
    largest,
    make_bills,
    tier,
    total_points,
)


def print_menu():
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def parse_strict_int(raw_text):
    cleaned = raw_text.strip()
    if not cleaned:
        return None
    if cleaned[0] in ("+", "-"):
        if len(cleaned) == 1 or not cleaned[1:].isdigit():
            return None
        return int(cleaned)
    if not cleaned.isdigit():
        return None
    return int(cleaned)


def handle_view_history(bills):
    if not bills:
        print("Chưa có hóa đơn nào.")
        return
    for index, amount in enumerate(bills, start=1):
        print(f"{index}. {format_vnd(amount)}")
    points = total_points(bills)
    rank = tier(points)
    print(f"Điểm: {points} - Hạng: {rank}")


def handle_add_bill(bills):
    raw_amount = input("Số tiền hóa đơn (đồng): ")
    amount = parse_strict_int(raw_amount)
    if amount is None:
        print("Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000")
        return
    try:
        new_points = add_bill(bills, amount)
        print(f"Đã thêm hóa đơn {format_vnd(amount)}. Điểm mới: {new_points}.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def handle_count_big(bills):
    raw_threshold = input("Ngưỡng (đồng): ")
    threshold = parse_strict_int(raw_threshold)
    if threshold is None or threshold <= 0:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return
    matched_count = count_big(bills, threshold)
    print(f"Có {matched_count} hóa đơn từ {format_vnd(threshold)} trở lên.")


def handle_largest_bill(bills):
    max_bill = largest(bills)
    if max_bill is None:
        print("Chưa có hóa đơn nào.")
        return
    print(f"Hóa đơn lớn nhất: {format_vnd(max_bill)}")


def main():
    bills = make_bills()
    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                handle_view_history(bills)
            case "2":
                handle_add_bill(bills)
            case "3":
                handle_count_big(bills)
            case "4":
                handle_largest_bill(bills)
            case "5":
                print("Cảm ơn quý khách. Hẹn gặp lại!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        print()


if __name__ == "__main__":
    main()