from kho_sach import (
    add_book,
    calc_inventory_summary,
    find_book,
    format_currency,
    get_top_stock_books,
    make_books,
    restock_book,
    sell_book,
)


def print_menu():
    """Hiển thị menu chức năng chính của hệ thống Fahasa."""
    print("===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")


def parse_positive_int(raw_text, error_message):
    """Chuyển chuỗi nhập từ bàn phím sang số nguyên dương, ném ValueError nếu sai."""
    cleaned = raw_text.strip()
    if not cleaned or not cleaned.isdigit():
        raise ValueError(error_message)
    value = int(cleaned)
    if value <= 0:
        raise ValueError(error_message)
    return value


def handle_view_inventory(books):
    """Xử lý chức năng 1: In danh sách kho và tổng kết số lượng, trị giá."""
    for index, book in enumerate(books, start=1):
        formatted_price = format_currency(book[3])
        print(f"{index}. {book[0]} | {book[1]} | tồn {book[2]} | {formatted_price}")

    total_titles, total_copies, total_value = calc_inventory_summary(books)
    print(
        f"Tổng: {total_titles} đầu sách, {total_copies} cuốn, "
        f"trị giá {format_currency(total_value)}"
    )


def handle_import_book(books):
    """Xử lý chức năng 2: Nhập thêm sách cũ hoặc tạo đầu sách mới."""
    raw_code = input("Mã sách: ")
    normalized_code = raw_code.strip().upper()

    if not normalized_code:
        try:
            add_book(books, raw_code, "", 1, 1)
        except ValueError as err:
            print(f"Lỗi: {err}")
        return

    existing_book = find_book(books, normalized_code)

    if existing_book is not None:
        print(f"Mã đã có: {existing_book[1]} (tồn {existing_book[2]}).")
        raw_qty = input("Số lượng nhập thêm: ")
        try:
            add_qty = parse_positive_int(
                raw_qty, "Số lượng phải là số nguyên dương"
            )
            updated_book = restock_book(books, normalized_code, add_qty)
            print(f"Đã cộng thêm sách. Tồn mới: {updated_book[2]}.")
        except ValueError as err:
            print(f"Lỗi: {err}")
    else:
        title = input("Tên sách: ")
        raw_price = input("Giá bán (đồng): ")
        raw_qty = input("Số lượng nhập: ")
        try:
            if not title.strip():
                add_book(books, normalized_code, title, 1, 1)
            price = parse_positive_int(
                raw_price, "Giá bán phải là số nguyên dương"
            )
            quantity = parse_positive_int(
                raw_qty, "Số lượng phải là số nguyên dương"
            )
            created_book = add_book(
                books, normalized_code, title, quantity, price
            )
            print(
                f"Đã thêm sách mới {created_book[0]}. "
                f"Kho có {len(books)} đầu sách."
            )
        except ValueError as err:
            print(f"Lỗi: {err}")


def handle_sell_book(books):
    """Xử lý chức năng 3: Bán sách và cập nhật số lượng tồn."""
    raw_code = input("Mã sách: ")
    normalized_code = raw_code.strip().upper()

    if find_book(books, normalized_code) is None:
        print(f"Lỗi: Mã sách {normalized_code} không có trong kho")
        return

    raw_qty = input("Số lượng bán: ")
    try:
        sell_qty = parse_positive_int(
            raw_qty, "Số lượng phải là số nguyên dương"
        )
        updated_book = sell_book(books, normalized_code, sell_qty)
        print(
            f"Đã bán {sell_qty} cuốn {updated_book[1]}. "
            f"Còn lại: {updated_book[2]}."
        )
    except ValueError as err:
        print(f"Lỗi: {err}")


def handle_top_books(books):
    """Xử lý chức năng 4: In Top 3 đầu sách tồn kho nhiều nhất."""
    top_books = get_top_stock_books(books, top_n=3)
    print("Top 3 sách tồn nhiều nhất:")
    for index, book in enumerate(top_books, start=1):
        formatted_price = format_currency(book[3])
        print(f"{index}. {book[0]} | {book[1]} | tồn {book[2]} | {formatted_price}")


def main():
    """Vòng lặp điều khiển menu chính của chương trình."""
    books = make_books()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            handle_view_inventory(books)
        elif choice == "2":
            handle_import_book(books)
        elif choice == "3":
            handle_sell_book(books)
        elif choice == "4":
            handle_top_books(books)
        elif choice == "5":
            print("Đã đóng sổ kho. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        print()


if __name__ == "__main__":
    main()