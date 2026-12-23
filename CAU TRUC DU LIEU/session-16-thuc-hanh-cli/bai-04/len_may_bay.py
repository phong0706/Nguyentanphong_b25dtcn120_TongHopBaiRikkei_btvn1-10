"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

import re
import unicodedata

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def normalize_text(text):
    """Bỏ khoảng trắng hai đầu, không phân biệt hoa thường và kiểu gõ dấu."""
    return unicodedata.normalize("NFC", text.strip()).casefold()


def boarding_key(passenger):
    """Khóa so sánh: nhóm tăng dần, hàng giảm dần (đổi dấu), chữ ghế tăng dần."""
    row, letter = parse_seat(passenger[2])
    return group_rank(passenger[1]), -row, letter


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    seat = text.strip().upper()
    # 1-2 chữ số rồi đến một chữ A-F
    match = re.fullmatch(r"([0-9]{1,2})([A-F])", seat)
    if not match or not 1 <= int(match.group(1)) <= 40:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    return int(match.group(1)), match.group(2)


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    target = normalize_text(name)
    for rank, group in enumerate(GROUPS):
        if normalize_text(group) == target:
            return rank
    raise ValueError("Nhóm phải là một trong: " + ", ".join(GROUPS))


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    ticket_code = ticket.strip().upper()
    if not re.fullmatch(r"VJ[0-9]{4}", ticket_code):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")
    for passenger in passengers:
        if passenger[0] == ticket_code:
            raise ValueError(f"Hành khách đã check-in: {ticket_code}")
    rank = group_rank(group)
    row, letter = parse_seat(seat)
    seat_code = f"{row}{letter}"  # dạng chuẩn, ví dụ 05a -> 5A
    for passenger in passengers:
        if passenger[2] == seat_code:
            raise ValueError(f"Ghế {seat_code} đã có người")
    # Mọi dữ liệu hợp lệ mới thêm vào danh sách
    passengers.append([ticket_code, GROUPS[rank], seat_code])
    return ticket_code


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    order = [passenger[:] for passenger in passengers]  # bản chép
    for i in range(1, len(order)):
        current = order[i]
        current_key = boarding_key(current)
        j = i - 1
        # Dời các khách phải lên sau current sang phải một ô
        while j >= 0 and boarding_key(order[j]) > current_key:
            order[j + 1] = order[j]
            j -= 1
        order[j + 1] = current
    return order


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    error = f"Số khách phải từ 1 đến {len(passengers)}"
    try:
        k = int(k_text.strip())
    except ValueError:
        raise ValueError(error) from None
    if not 1 <= k <= len(passengers):
        raise ValueError(error)
    tickets = [passenger[0] for passenger in boarding_order(passengers)[:k]]
    # Giữ nguyên object list, chỉ bỏ những khách đã được mời
    passengers[:] = [p for p in passengers if p[0] not in tickets]
    return tickets