from van_don import (
    check_digit,
    clean,
    invalid_codes,
    is_valid,
    make_parcels,
    normalize,
    receive,
)


def print_menu():
    print("===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def handle_check_waybill():
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    sub_choice = input("Chọn: ").strip()
    if sub_choice == "1":
        raw_code = input("Mã vận đơn: ")
        try:
            cleaned = normalize(raw_code)
        except ValueError as err:
            print(f"Lỗi: {err}")
            return
        if is_valid(cleaned):
            print(f"Mã {cleaned} hợp lệ.")
        else:
            print(f"Mã {cleaned} sai chữ số kiểm tra.")
    elif sub_choice == "2":
        raw_nine = input("9 chữ số đầu: ")
        try:
            digit = check_digit(raw_nine)
            cleaned_nine = clean(raw_nine)
            print(f"Mã đầy đủ: JT{cleaned_nine}{digit}")
        except ValueError as err:
            print(f"Lỗi: {err}")
    else:
        print("Lựa chọn không hợp lệ.")


def handle_receive_parcel(parcels):
    raw_code = input("Mã vận đơn: ")
    receiver = input("Người nhận: ")
    try:
        parcel = receive(parcels, raw_code, receiver)
        print(f"Đã nhận đơn {parcel['code']} cho {parcel['receiver']}.")
    except ValueError as err:
        msg = str(err)
        if msg == "Mã vận đơn sai chữ số kiểm tra":
            print(msg)
        else:
            print(f"Lỗi: {msg}")


def handle_check_batch():
    raw_batch = input("Nhập lô mã (cách nhau bởi dấu phẩy): ").strip()
    if not raw_batch:
        print("Hợp lệ 0/0 mã.")
        return
    raw_items = [item.strip() for item in raw_batch.split(",") if item.strip()]
    total_count = len(raw_items)
    if total_count == 0:
        print("Hợp lệ 0/0 mã.")
        return
    bad_list = invalid_codes(raw_items)
    valid_count = total_count - len(bad_list)
    print(f"Hợp lệ {valid_count}/{total_count} mã.")
    if bad_list:
        print(f"Mã sai: {', '.join(bad_list)}")


def handle_view_parcels(parcels):
    if not parcels:
        print("Chưa có đơn nào được nhận.")
        return
    for index, parcel in enumerate(parcels, start=1):
        print(f"{index}. {parcel['code']} - {parcel['receiver']}")


def main():
    parcels = make_parcels()
    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            handle_check_waybill()
        elif choice == "2":
            handle_receive_parcel(parcels)
        elif choice == "3":
            handle_check_batch()
        elif choice == "4":
            handle_view_parcels(parcels)
        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()