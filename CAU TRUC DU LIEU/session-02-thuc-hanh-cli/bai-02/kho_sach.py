SAMPLE_BOOKS = [
    ["FB001", "Đắc Nhân Tâm", 12, 86000],
    ["FB002", "Nhà Giả Kim", 25, 79000],
    ["FB003", "Tuổi Trẻ Đáng Giá Bao Nhiêu", 8, 90000],
    ["FB004", "Cây Cam Ngọt Của Tôi", 25, 108000],
    ["FB005", "Mắt Biếc", 4, 110000],
]


def make_books():
    """Trả về bản sao độc lập của danh sách sách mẫu ban đầu."""
    return [book[:] for book in SAMPLE_BOOKS]


def format_currency(amount):
    """Định dạng số tiền nguyên thành chuỗi có dấu chấm phân tách hàng nghìn."""
    return f"{amount:,}".replace(",", ".") + "đ"


def find_book(books, book_code):
    """Tìm đầu sách theo mã (không phân biệt hoa thường). Trả về list sách hoặc None."""
    if not isinstance(book_code, str):
        return None
    normalized_code = book_code.strip().upper()
    for book in books:
        if book[0].strip().upper() == normalized_code:
            return book
    return None


def calc_inventory_summary(books):
    """Tính tổng số đầu sách, tổng số cuốn tồn và tổng giá trị tồn kho."""
    total_titles = len(books)
    total_copies = 0
    total_value = 0

    for book in books:
        total_copies += book[2]
        total_value += book[2] * book[3]

    return total_titles, total_copies, total_value


def add_book(books, book_code, title, quantity, price):
    """
    Thêm đầu sách mới vào cuối kho.
    Kiểm tra dữ liệu hợp lệ và ném ValueError nếu vi phạm.
    """
    if not isinstance(book_code, str) or not book_code.strip():
        raise ValueError("Mã sách không được để trống")

    normalized_code = book_code.strip().upper()

    if find_book(books, normalized_code) is not None:
        raise ValueError(f"Mã sách {normalized_code} đã tồn tại")

    if not isinstance(title, str) or not title.strip():
        raise ValueError("Tên sách không được để trống")

    if isinstance(price, bool) or not isinstance(price, int) or price <= 0:
        raise ValueError("Giá bán phải là số nguyên dương")

    if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity <= 0:
        raise ValueError("Số lượng phải là số nguyên dương")

    new_book = [normalized_code, title.strip(), quantity, price]
    books.append(new_book)
    return new_book


def restock_book(books, book_code, quantity):
    """Cộng dồn số lượng nhập thêm cho đầu sách đã có trong kho."""
    if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity <= 0:
        raise ValueError("Số lượng phải là số nguyên dương")

    normalized_code = book_code.strip().upper() if isinstance(book_code, str) else ""
    target_book = find_book(books, normalized_code)

    if target_book is None:
        raise ValueError(f"Mã sách {normalized_code} không có trong kho")

    target_book[2] += quantity
    return target_book


def sell_book(books, book_code, quantity):
    """Bán sách theo mã và số lượng; trừ tồn kho nếu hợp lệ."""
    normalized_code = book_code.strip().upper() if isinstance(book_code, str) else ""
    target_book = find_book(books, normalized_code)

    if target_book is None:
        raise ValueError(f"Mã sách {normalized_code} không có trong kho")

    if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity <= 0:
        raise ValueError("Số lượng phải là số nguyên dương")

    current_stock = target_book[2]
    if quantity > current_stock:
        raise ValueError(f"Không đủ sách: còn {current_stock} cuốn")

    target_book[2] -= quantity
    return target_book


def get_top_stock_books(books, top_n=3):
    """
    Trả về danh sách tối đa top_n đầu sách có số tồn nhiều nhất.
    Tồn bằng nhau giữ nguyên thứ tự gốc; danh sách books ban đầu không bị thay đổi.
    """
    sorted_books = sorted(books, key=lambda book: -book[2])
    return sorted_books[:top_n]