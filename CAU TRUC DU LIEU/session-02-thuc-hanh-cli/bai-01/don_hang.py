## Phần 2: Triển khai Code (`don_hang.py` & `main.py`)
SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Trả về bản sao độc lập của danh sách đơn mẫu."""
    return [order[:] for order in SAMPLE_ORDERS]


def format_currency(amount):
    """Định dạng số nguyên thành chuỗi tiền tệ phân tách hàng nghìn bằng dấu chấm."""
    return f"{amount:,}".replace(",", ".") + "đ"


def calc_total_cod(orders):
    """Tính tổng tiền thu hộ của toàn bộ danh sách đơn."""
    total_cod = 0
    for order in orders:
        total_cod += order[3]
    return total_cod


def add_order(orders, order_code, recipient, district, cod_amount):
    """
    Kiểm tra dữ liệu và thêm đơn mới vào cuối danh sách orders.
    Ném ValueError nếu dữ liệu không hợp lệ.
    """
    if not isinstance(order_code, str) or not order_code.strip():
        raise ValueError("Mã đơn không được để trống")

    normalized_code = order_code.strip().upper()

    for existing_order in orders:
        if existing_order[0].strip().upper() == normalized_code:
            raise ValueError(f"Mã đơn {normalized_code} đã tồn tại")

    if not isinstance(recipient, str) or not recipient.strip():
        raise ValueError("Tên người nhận không được để trống")

    if not isinstance(district, str) or not district.strip():
        raise ValueError("Tên quận không được để trống")

    if (
        isinstance(cod_amount, bool)
        or not isinstance(cod_amount, int)
        or cod_amount < 0
    ):
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    new_order = [
        normalized_code,
        recipient.strip(),
        district.strip(),
        cod_amount,
    ]
    orders.append(new_order)
    return new_order


def find_order(orders, order_code):
    """
    Tìm kiếm tuyến tính đơn hàng theo mã từ đầu danh sách.
    Trả về tuple (don_tim_thay, so_lan_so_sanh).
    """
    normalized_code = order_code.strip().upper() if isinstance(order_code, str) else ""
    comparisons = 0

    for order in orders:
        comparisons += 1
        if order[0].strip().upper() == normalized_code:
            return order, comparisons

    return None, comparisons


def count_by_district(orders, district):
    """Đếm số lượng đơn giao trong quận (không phân biệt hoa thường)."""
    if not isinstance(district, str):
        return 0

    target_district = district.strip().lower()
    count = 0

    for order in orders:
        if order[2].strip().lower() == target_district:
            count += 1

    return count