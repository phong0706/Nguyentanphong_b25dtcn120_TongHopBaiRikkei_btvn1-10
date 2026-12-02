SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Vũ Quốc Huy", 32],
    ["QT609", "Đỗ Thị Quỳnh", 0],
]


def make_passengers():
    """Trả về bản sao độc lập của 6 hành khách mẫu đã sắp xếp tăng dần theo mã."""
    return [passenger[:] for passenger in SAMPLE_PASSENGERS]


def validate_booking_code(booking_code):
    """Kiểm tra mã đặt chỗ hợp lệ: gồm đúng 2 chữ cái A-Z theo sau bởi 3 chữ số."""
    if not isinstance(booking_code, str):
        return False
    code = booking_code.strip().upper()
    if len(code) != 5:
        return False
    letters_part = code[:2]
    digits_part = code[2:]
    return (
        letters_part.isalpha()
        and letters_part.isascii()
        and digits_part.isdigit()
        and digits_part.isascii()
    )


def check_in(passengers, booking_code, full_name, baggage_kg):
    """
    Kiểm tra hợp lệ và chèn hành khách vào đúng vị trí để danh sách luôn tăng dần theo mã.
    Trả về vị trí 1-based sau khi chèn; ném ValueError nếu dữ liệu không hợp lệ.
    """
    if not validate_booking_code(booking_code):
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")

    normalized_code = booking_code.strip().upper()

    if not isinstance(full_name, str) or not full_name.strip():
        raise ValueError("Họ tên không được để trống")

    if (
        isinstance(baggage_kg, bool)
        or not isinstance(baggage_kg, int)
        or baggage_kg < 0
        or baggage_kg > 40
    ):
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40")

    insert_index = 0
    total = len(passengers)

    while insert_index < total:
        current_code = passengers[insert_index][0]
        if current_code == normalized_code:
            raise ValueError(f"Mã đặt chỗ {normalized_code} đã check-in")
        if current_code > normalized_code:
            break
        insert_index += 1

    new_passenger = [normalized_code, full_name.strip(), baggage_kg]
    passengers.insert(insert_index, new_passenger)
    return insert_index + 1


def linear_search(passengers, booking_code):
    """
    Tìm kiếm tuần tự hành khách theo mã đặt chỗ từ đầu đến cuối.
    Trả về tuple (hanh_khach_tim_thay, so_lan_so_sanh).
    """
    target_code = booking_code.strip().upper() if isinstance(booking_code, str) else ""
    comparisons = 0

    for passenger in passengers:
        comparisons += 1
        if passenger[0] == target_code:
            return passenger, comparisons

    return None, comparisons


def early_stop_search(passengers, booking_code):
    """
    Tìm kiếm có dừng sớm trên danh sách đã sắp xếp tăng dần theo mã đặt chỗ.
    Dừng ngay khi gặp mã bằng hoặc lớn hơn mã cần tìm.
    Trả về tuple (hanh_khach_tim_thay, so_lan_so_sanh).
    """
    target_code = booking_code.strip().upper() if isinstance(booking_code, str) else ""
    comparisons = 0

    for passenger in passengers:
        comparisons += 1
        if passenger[0] == target_code:
            return passenger, comparisons
        if passenger[0] > target_code:
            return None, comparisons

    return None, comparisons


def baggage_stats(passengers):
    """
    Tính tổng khối lượng hành lý (kg) và số hành khách có hành lý vượt 20 kg.
    Chỉ dùng biến đơn, đảm bảo bộ nhớ phụ O(1).
    """
    total_kg = 0
    overweight_count = 0

    for passenger in passengers:
        weight = passenger[2]
        total_kg += weight
        if weight > 20:
            overweight_count += 1

    return total_kg, overweight_count