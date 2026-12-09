# Module đơn thuốc: mỗi đơn là list [mã đơn, trạng thái "MOI" hoặc "HUY", số tiền]
# Các thao tác dọn danh sách làm tại chỗ, không dùng pop, remove, insert


def make_orders():
    # Dữ liệu mẫu: 9 đơn, 2 đơn HUY, PC1003 và PC1005 gửi trùng liền nhau
    return [
        ["PC1001", "MOI", 120000],
        ["PC1002", "HUY", 85000],
        ["PC1003", "MOI", 150000],
        ["PC1003", "MOI", 150000],
        ["PC1004", "MOI", 60000],
        ["PC1005", "MOI", 200000],
        ["PC1005", "MOI", 200000],
        ["PC1006", "HUY", 45000],
        ["PC1007", "MOI", 99000],
    ]


def parse_ma(code):
    # Chuẩn hóa mã đơn về dạng PC + 4 chữ số, sai thì báo lỗi
    text = code.strip().upper()
    if len(text) != 6 or not text.startswith("PC"):
        raise ValueError("Mã đơn không hợp lệ")
    if not (text[2:].isascii() and text[2:].isdigit()):
        raise ValueError("Mã đơn không hợp lệ")
    return text


def parse_tien(text):
    # Số tiền phải là số nguyên dương
    text = text.strip()
    if not (text.isascii() and text.isdigit()) or int(text) <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")
    return int(text)


def add_order(orders, ma, tien):
    # Thêm đơn MOI vào cuối danh sách, trả về mã đơn
    orders.append([ma, "MOI", tien])
    return ma


def cancel_order(orders, code):
    # Đổi mọi đơn MOI có mã này thành HUY, trả về số đơn đã hủy
    ma = parse_ma(code)
    count = 0
    for order in orders:
        if order[0] == ma and order[1] == "MOI":
            order[1] = "HUY"
            count += 1
    if count == 0:
        raise ValueError("Không có đơn MOI " + ma)
    return count


def compact(orders):
    # Dồn đơn MOI lên đầu, giữ thứ tự giữa chúng, làm tại chỗ một lượt
    # Trả về (số đơn giữ lại, số lần gán)
    write = 0      # vị trí sẽ ghi đơn tiếp theo
    assigns = 0    # đếm số lần gán
    for read in range(len(orders)):
        if orders[read][1] == "MOI":
            if write != read:
                orders[write] = orders[read]
                assigns += 1
            write += 1
    return write, assigns


def drop_cancelled(orders):
    # Bỏ đơn HUY, trả về số đơn đã bỏ
    kept, _ = compact(orders)
    removed = len(orders) - kept
    del orders[kept:]    # cắt phần đuôi một lần duy nhất
    return removed


def merge_duplicates(orders):
    # Gộp đơn có mã trùng liền nhau, giữ đơn đầu mỗi nhóm, trả về số đơn đã gộp
    write = 0
    for read in range(len(orders)):
        if write == 0 or orders[read][0] != orders[write - 1][0]:
            orders[write] = orders[read]
            write += 1
    removed = len(orders) - write
    del orders[write:]
    return removed


def reverse_in_place(orders):
    # Đảo thứ tự bằng hai chỉ số đi vào từ hai đầu
    left = 0
    right = len(orders) - 1
    while left < right:
        orders[left], orders[right] = orders[right], orders[left]
        left += 1
        right -= 1