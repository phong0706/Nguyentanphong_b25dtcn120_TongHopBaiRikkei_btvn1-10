"""Nghiệp vụ bảng giá rau củ. Không gọi input(), print()."""
import unicodedata

MIN_PRICE = 1000
MAX_PRICE = 500000
PRICE_ERROR = "Giá phải là số nguyên từ 1000 đến 500000"


def make_items():
    """Dữ liệu mẫu, theo thứ tự hàng về."""
    return [["Cà chua", 25000], ["Hành lá", 8000], ["Khoai tây", 32000],
            ["Cải ngọt", 18000], ["Cà rốt", 22000]]


def normalize_name(name):
    """Bỏ khoảng trắng hai đầu, không phân biệt hoa thường."""
    # NFC: chữ có dấu gõ kiểu dựng sẵn hay tổ hợp đều giống nhau
    return unicodedata.normalize("NFC", name.strip()).casefold()


def parse_price(text):
    """Đổi chuỗi thành giá hợp lệ, sai thì báo ValueError."""
    digits = text.strip()
    # Chỉ nhận chữ số 0-9: loại số âm, số thập phân, chữ, chuỗi rỗng
    if not (digits.isascii() and digits.isdigit()):
        raise ValueError(PRICE_ERROR)
    digits = digits.lstrip("0")
    # Chặn chuỗi quá dài trước khi gọi int()
    if len(digits) > len(str(MAX_PRICE)):
        raise ValueError(PRICE_ERROR)
    price = int(digits or "0")
    if not MIN_PRICE <= price <= MAX_PRICE:
        raise ValueError(PRICE_ERROR)
    return price


def find_item(items, name):
    """Trả về vị trí mặt hàng, không có thì trả về -1."""
    target = normalize_name(name)
    for index, item in enumerate(items):
        if normalize_name(item[0]) == target:
            return index
    return -1


def add_item(items, name, price_text):
    """Thêm mặt hàng vào cuối list, trả về tên đã thêm."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên mặt hàng không được để trống")
    if find_item(items, clean_name) != -1:
        raise ValueError(f"Mặt hàng đã có: {clean_name}")
    price = parse_price(price_text)  # kiểm tra xong mới sửa list
    items.append([clean_name, price])
    return clean_name


def change_price(items, name, price_text):
    """Đổi giá, trả về tên đang lưu trong bảng."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên mặt hàng không được để trống")
    index = find_item(items, clean_name)
    if index == -1:
        raise ValueError(f"Không có mặt hàng {clean_name}")
    items[index][1] = parse_price(price_text)
    return items[index][0]


def sorted_board(items):
    """Selection sort trên bản chép: theo giá, cùng giá thì theo tên."""
    board = [[name, price] for name, price in items]  # chép từng cặp
    # Tính khóa một lần để không chuẩn hóa tên hàng triệu lần
    keys = [(price, normalize_name(name)) for name, price in board]
    for i in range(len(board) - 1):
        min_index = i
        for j in range(i + 1, len(board)):
            if keys[j] < keys[min_index]:
                min_index = j
        if min_index != i:
            board[i], board[min_index] = board[min_index], board[i]
            keys[i], keys[min_index] = keys[min_index], keys[i]
    return board


def cheapest(items, k_text):
    """Trả về k món rẻ nhất."""
    error = f"Số mặt hàng phải từ 1 đến {len(items)}"
    try:
        k = int(k_text.strip())
    except ValueError:
        raise ValueError(error) from None
    if not 1 <= k <= len(items):
        raise ValueError(error)
    return sorted_board(items)[:k]