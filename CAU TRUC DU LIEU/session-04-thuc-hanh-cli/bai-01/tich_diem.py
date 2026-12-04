"""Nghiệp vụ thẻ thành viên Highlands Coffee: lịch sử hóa đơn của một hội viên.

Lịch sử là list số tiền các hóa đơn (đồng), cũ trước mới sau. Các hàm tính toán viết bằng ĐỆ QUY, không dùng vòng lặp.
"""
SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def make_bills(initial=None):
    if initial is None:
        return list(SAMPLE_BILLS)
    return list(initial)


def tier(points):
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"


def format_vnd(amount):
    return f"{amount:,}đ".replace(",", ".")


def total_points(bills):
    if not bills:
        return 0
    return (bills[0] // 10000) + total_points(bills[1:])


def count_big(bills, threshold):
    if not bills:
        return 0
    current_match = 1 if bills[0] >= threshold else 0
    return current_match + count_big(bills[1:], threshold)


def largest(bills):
    if not bills:
        return None
    if len(bills) == 1:
        return bills[0]
    rest_largest = largest(bills[1:])
    return bills[0] if bills[0] > rest_largest else rest_largest


def add_bill(bills, amount):
    if isinstance(amount, bool) or not isinstance(amount, int) or amount < 1000 or amount > 5000000:
        raise ValueError("Số tiền phải là số nguyên từ 1.000 đến 5.000.000")
    bills.append(amount)
    return total_points(bills)