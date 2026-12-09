# Module sơ đồ ghế CGV: các hàm nghiệp vụ không gọi input() hay print()

MAX_ROWS = 26  # hàng A đến Z
MAX_COLS = 30


def make_hall(rows, cols):
    # Tạo sơ đồ phòng, mỗi hàng là một list riêng
    # Kích thước phải là số nguyên trong khoảng cho phép, không thì báo lỗi
    for value in (rows, cols):
        if not isinstance(value, int) or isinstance(value, bool):
            raise ValueError("Kích thước phòng không hợp lệ")
    if not 1 <= rows <= MAX_ROWS or not 1 <= cols <= MAX_COLS:
        raise ValueError("Kích thước phòng không hợp lệ")
    # Không dùng [["."] * cols] * rows vì mọi hàng sẽ trỏ tới cùng một list
    return [["."] * cols for _ in range(rows)]


def make_sample_hall():
    # Phòng mẫu 5 hàng x 10 ghế, đã đặt sẵn A3, A4, C5, C6, C7, E1
    hall = make_hall(5, 10)
    for ten in ["A3", "A4", "C5", "C6", "C7", "E1"]:
        book(hall, ten)
    return hall


def parse_seat(hall, name):
    # Đổi tên ghế như "C5" thành (chỉ số hàng, chỉ số ghế), tính từ 0
    # Sai định dạng hoặc ngoài phòng thì raise ValueError
    rows = len(hall)
    cols = len(hall[0])
    text = name.strip().upper()
    if len(text) < 2:
        raise ValueError("Ghế không hợp lệ")
    letter = text[0]
    digits = text[1:]
    if not ("A" <= letter <= "Z") or not (digits.isascii() and digits.isdigit()):
        raise ValueError("Ghế không hợp lệ")
    row = ord(letter) - ord("A")
    col = int(digits) - 1
    if row >= rows or col < 0 or col >= cols:
        raise ValueError("Ghế ngoài phòng chiếu")
    return row, col


def seat_name(row, col):
    # Đổi (chỉ số hàng, chỉ số ghế) thành tên ghế, ví dụ (2, 4) thành "C5"
    return chr(ord("A") + row) + str(col + 1)


def book(hall, name):
    # Đặt ghế, trả về tên ghế đã đặt; lỗi thì raise ValueError
    row, col = parse_seat(hall, name)
    ten = seat_name(row, col)
    if hall[row][col] == "X":
        raise ValueError("Ghế " + ten + " đã có người đặt")
    hall[row][col] = "X"
    return ten


def cancel(hall, name):
    # Hủy ghế, trả về tên ghế đã hủy; lỗi thì raise ValueError
    row, col = parse_seat(hall, name)
    ten = seat_name(row, col)
    if hall[row][col] == ".":
        raise ValueError("Ghế " + ten + " chưa được đặt")
    hall[row][col] = "."
    return ten


def free_count(hall):
    # Trả về (số ghế trống, tổng số ghế) trên toàn phòng
    free = sum(row.count(".") for row in hall)
    total = len(hall) * len(hall[0])
    return free, total


def find_block(hall, k):
    # Tìm khối k ghế trống liền nhau, duyệt từng hàng từ trên xuống, trong hàng từ trái sang
    # Trả về (tên ghế đầu, tên ghế cuối) hoặc None
    if not isinstance(k, int) or isinstance(k, bool) or k < 1:
        return None
    for row_index, row in enumerate(hall):
        if k > len(row):
            continue
        # Mỗi ô là một ký tự, nên k ô trống liền nhau chính là chuỗi "." * k trong hàng
        text = "".join(row)
        start = text.find("." * k)
        if start != -1:
            return seat_name(row_index, start), seat_name(row_index, start + k - 1)
    return None


def render_hall(hall):
    # Vẽ sơ đồ ghế và dòng còn trống, trả về một chuỗi nhiều dòng
    lines = []
    for row_index, row in enumerate(hall):
        letter = chr(ord("A") + row_index)
        lines.append(letter + "  " + " ".join(row))
    lines.append("   ======MÀN HÌNH=====")
    free, total = free_count(hall)
    lines.append("Còn trống " + str(free) + "/" + str(total) + " ghế")
    return "\n".join(lines)