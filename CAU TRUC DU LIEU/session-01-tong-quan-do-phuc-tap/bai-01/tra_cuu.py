"""Tra cứu đơn hàng theo mã đơn, bỏ qua các đơn đã hủy và đếm số đơn đã xét."""


def find_order(orders, target_code):
    """Tìm đơn hàng có code == target_code trong danh sách orders.

    Bỏ qua các đơn có status == "Đã hủy" (vẫn tính vào số đơn đã xét).
    Trả về (index, checked_count) nếu tìm thấy, hoặc (None, checked_count) nếu không thấy.
    """
    checked_count = 0

    for index, order in enumerate(orders):
        checked_count += 1

        if order.get("status") == "Đã hủy":
            continue

        if order.get("code") == target_code:
            return index, checked_count

    return None, checked_count


if __name__ == "__main__":
    sample_orders = [
        {"code": "DH1001", "status": "Đang giao"},
        {"code": "DH1002", "status": "Đã giao"},
        {"code": "DH1003", "status": "Đã hủy"},
        {"code": "DH1004", "status": "Đang giao"},
    ]
    print("Tìm DH1001:", find_order(sample_orders, "DH1001"))
    print("Tìm DH1003 (đã hủy):", find_order(sample_orders, "DH1003"))
    print("Tìm DH1004:", find_order(sample_orders, "DH1004"))
    print("Tìm DH9999:", find_order(sample_orders, "DH9999"))