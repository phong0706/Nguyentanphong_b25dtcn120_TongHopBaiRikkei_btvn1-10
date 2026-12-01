"""Công cụ tra cứu đơn hàng dòng lệnh cho bộ phận CSKH Shopee."""


def find_order(orders, code):
    """Tìm đơn hàng theo mã code (không phân biệt hoa thường), dừng ngay khi thấy.

    Trả về (vị trí tính từ 1, số đơn đã xét); không có thì trả về (None, số đơn đã xét).
    """
    target = code.strip().upper()
    checked = 0
    for idx, order in enumerate(orders):
        checked += 1
        if order["code"].strip().upper() == target:
            return idx + 1, checked
    return None, checked


def count_status(orders, status):
    """Đếm số đơn có trạng thái status, không phân biệt hoa/thường."""
    target = " ".join(status.strip().lower().split())
    total = 0
    for order in orders:
        current = " ".join(order["status"].strip().lower().split())
        if current == target:
            total += 1
    return total


def orders_of(orders, buyer):
    """Trả về list mã đơn của khách buyer theo đúng thứ tự trong orders."""
    target = buyer.strip().lower()
    matched = []
    for order in orders:
        if order["buyer"].strip().lower() == target:
            matched.append(order["code"])
    return matched


def duplicate_codes(orders):
    """Trả về list các mã đơn xuất hiện >= 2 lần, mỗi mã 1 lần, xếp tăng dần."""
    if not orders:
        return []

    codes = [order["code"] for order in orders]
    codes.sort()

    result = []
    prev_dup = None
    i = 0
    while i + 1 < len(codes):
        if codes[i] == codes[i + 1] and codes[i] != prev_dup:
            result.append(codes[i])
            prev_dup = codes[i]
        i += 1
    return result


def handle(orders, line):
    """Xử lý một dòng lệnh và trả về chuỗi kết quả."""
    if line is None or not line.strip():
        return "Chưa nhập lệnh."

    parts = line.strip().split()
    cmd = parts[0].upper()

    if cmd == "TIM":
        if len(parts) < 2:
            return "Thiếu thông tin. Cú pháp: TIM <mã đơn>"
        code = parts[1].upper()
        pos, checked = find_order(orders, code)
        if pos is None:
            return f"Không tìm thấy {code} (đã xét {checked} đơn)."
        status = orders[pos - 1]["status"]
        return f"Đơn {code}: {status} (vị trí {pos}, đã xét {checked} đơn)."

    if cmd == "DEM":
        if len(parts) < 2:
            return "Thiếu thông tin. Cú pháp: DEM <trạng thái>"
        status_text = " ".join(parts[1:]).lower()
        count = count_status(orders, status_text)
        return f'Có {count} đơn "{status_text}".'

    if cmd == "KHACH":
        if len(parts) < 2:
            return "Thiếu thông tin. Cú pháp: KHACH <mã khách>"
        buyer = parts[1].lower()
        matched = orders_of(orders, buyer)
        if not matched:
            return f"Khách {buyer} chưa có đơn."
        return f"Khách {buyer} có {len(matched)} đơn: {', '.join(matched)}."

    if cmd == "TRUNG":
        dups = duplicate_codes(orders)
        if not dups:
            return "Không có mã đơn trùng."
        return f"Có {len(dups)} mã đơn trùng: {', '.join(dups)}."

    return f"Lệnh không hợp lệ: {cmd}"


if __name__ == "__main__":
    sample_orders = [
        {"code": "DH1001", "buyer": "an.nguyen", "status": "Đã giao"},
        {"code": "DH1002", "buyer": "binh.tran", "status": "Đang giao"},
        {"code": "DH1003", "buyer": "an.nguyen", "status": "Chờ lấy hàng"},
        {"code": "DH1004", "buyer": "chi.le", "status": "Đang giao"},
        {"code": "DH1002", "buyer": "minh.do", "status": "Đã hủy"},
        {"code": "DH1005", "buyer": "an.nguyen", "status": "Đã giao"},
    ]

    demo_lines = [
        "TIM dh1004",
        "TIM DH9999",
        "  dem   đang giao ",
        "KHACH An.Nguyen",
        "KHACH dung.pham",
        "TRUNG",
        "TIM",
        "XOA DH1001",
        "   ",
    ]

    for sample_line in demo_lines:
        result = handle(sample_orders, sample_line)
        print(f"Lệnh: {sample_line} => Kết quả: {result}")