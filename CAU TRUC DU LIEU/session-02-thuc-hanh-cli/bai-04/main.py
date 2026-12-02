from doanh_so import (
    add_sales,
    average_sales,
    best_and_worst,
    count_kpi,
    find_staff_index,
    make_staff,
    rank_staff,
    remove_staff,
)


def print_main_menu():
    """Hiển thị menu chính của hệ thống bảng doanh số TGDĐ Quận 7."""
    print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")


def parse_positive_int(raw_text, error_message):
    """Chuyển chuỗi nhập từ bàn phím sang số nguyên dương (> 0), ném ValueError nếu sai."""
    cleaned = raw_text.strip()
    if not cleaned or not cleaned.isdigit() or not cleaned.isascii():
        raise ValueError(error_message)
    value = int(cleaned)
    if value <= 0:
        raise ValueError(error_message)
    return value


def print_staff_rows(staff_list):
    """In danh sách nhân viên kèm số thứ tự từ 1."""
    for index, member in enumerate(staff_list, start=1):
        print(f"{index}. {member[0]} | {member[1]} | {member[2]} triệu")


def handle_view_sales(staff):
    """Xử lý chức năng 1: Xem bảng theo thứ tự gốc hoặc xếp hạng giảm dần."""
    if not staff:
        print("Chưa có nhân viên nào.")
        return

    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    sub_choice = input("Chọn cách xem: ").strip()

    if sub_choice == "1":
        print_staff_rows(staff)
    elif sub_choice == "2":
        ranked = rank_staff(staff)
        print_staff_rows(ranked)
    else:
        print("Lựa chọn không hợp lệ.")


def handle_update_staff(staff):
    """Xử lý chức năng 2: Cộng doanh số đơn mới hoặc xóa nhân viên nghỉ việc."""
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
    sub_choice = input("Chọn thao tác: ").strip()

    if sub_choice == "1":
        raw_code = input("Mã nhân viên: ")
        normalized_code = raw_code.strip().upper()
        if find_staff_index(staff, normalized_code) == -1:
            print(f"Lỗi: Không có nhân viên {normalized_code}")
            return

        raw_amount = input("Doanh số đơn mới (triệu): ")
        try:
            amount = parse_positive_int(
                raw_amount, "Doanh số phải là số nguyên dương"
            )
            updated_member = add_sales(staff, normalized_code, amount)
            print(
                f"Đã cộng {amount} triệu cho {updated_member[0]} ({updated_member[1]}). "
                f"Doanh số mới: {updated_member[2]} triệu."
            )
        except ValueError as err:
            print(f"Lỗi: {err}")

    elif sub_choice == "2":
        raw_code = input("Mã nhân viên: ")
        try:
            removed_member = remove_staff(staff, raw_code)
            print(
                f"Đã xóa nhân viên {removed_member[0]} ({removed_member[1]})."
            )
        except ValueError as err:
            print(f"Lỗi: {err}")

    else:
        print("Lựa chọn không hợp lệ.")


def handle_best_and_worst(staff):
    """Xử lý chức năng 3: Hiển thị nhân viên doanh số cao nhất và thấp nhất."""
    if not staff:
        print("Chưa có nhân viên nào.")
        return

    best_member, worst_member = best_and_worst(staff)
    print(
        f"Cao nhất: {best_member[0]} | {best_member[1]} | {best_member[2]} triệu"
    )
    print(
        f"Thấp nhất: {worst_member[0]} | {worst_member[1]} | {worst_member[2]} triệu"
    )


def handle_statistics(staff):
    """Xử lý chức năng 4: Thống kê đạt KPI hoặc tính doanh số trung bình."""
    if not staff:
        print("Chưa có nhân viên nào.")
        return

    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    sub_choice = input("Chọn thống kê: ").strip()

    if sub_choice == "1":
        raw_kpi = input("Ngưỡng KPI (triệu): ")
        try:
            kpi = parse_positive_int(
                raw_kpi, "Ngưỡng KPI phải là số nguyên dương"
            )
            passed = count_kpi(staff, kpi)
            print(f"Đạt KPI {kpi} triệu: {passed}/{len(staff)} nhân viên.")
        except ValueError as err:
            print(f"Lỗi: {err}")

    elif sub_choice == "2":
        avg_sales = average_sales(staff)
        formatted_avg = f"{avg_sales:.1f}".replace(".", ",")
        print(f"Doanh số trung bình: {formatted_avg} triệu.")

    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp chính điều khiển chương trình TGDĐ Sales Board CLI."""
    staff = make_staff()

    while True:
        print_main_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            handle_view_sales(staff)
        elif choice == "2":
            handle_update_staff(staff)
        elif choice == "3":
            handle_best_and_worst(staff)
        elif choice == "4":
            handle_statistics(staff)
        elif choice == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        print()


if __name__ == "__main__":
    main()