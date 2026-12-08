# don_thuoc.py - Các hàm nghiệp vụ. Không gọi input() hay print().
# Mỗi đơn là list [mã đơn, trạng thái, số tiền], ví dụ ["PC1003", "MOI", 150000].
# Các hàm dọn danh sách làm TẠI CHỖ, một lượt, không dùng pop/remove/insert/reverse().


def make_orders():
    """Có sẵn: trả về 9 đơn mẫu, gồm 2 đơn HUY và 2 đơn trùng liền nhau.
    Dựng lại theo mô tả đề; nếu file gốc khác, giữ bản gốc."""
    return [
        ["PC1001", "MOI", 120000],
        ["PC1002", "HUY", 85000],
        ["PC1003", "MOI", 150000],
        ["PC1003", "MOI", 150000],
        ["PC1004", "MOI", 60000],
        ["PC1005", "MOI", 200000],
        ["PC1005", "MOI", 200000],
        ["PC1006", "HUY", 90000],
        ["PC1007", "MOI", 45000],
    ]


def parse_ma(ma_don):
    """Kiểm tra mã đơn dạng PC + 4 chữ số. Trả về mã đã chuẩn hóa (in hoa)."""
    s = ma_don.strip().upper()
    if len(s) != 6 or not s.startswith("PC") or not s[2:].isdigit():
        raise ValueError("Lỗi: Mã đơn không hợp lệ")
    return s


def parse_tien(chuoi_tien):
    """Đổi chuỗi thành số tiền nguyên dương. Báo lỗi nếu không hợp lệ."""
    s = chuoi_tien.strip()
    if not s.isdigit() or int(s) <= 0:
        raise ValueError("Lỗi: Số tiền phải là số nguyên dương")
    return int(s)


def add_order(orders, ma_don, tien):
    """Thêm đơn mới vào cuối danh sách với trạng thái MOI."""
    orders.append([ma_don, "MOI", tien])


def cancel_order(orders, ma_don):
    """Chuyển mọi đơn MOI có mã này sang HUY. Trả về số đơn vừa hủy."""
    dem = 0
    for don in orders:
        if don[0] == ma_don and don[1] == "MOI":
            don[1] = "HUY"
            dem += 1
    if dem == 0:
        raise ValueError(f"Lỗi: Không có đơn đang chờ mã {ma_don}")
    return dem


def compact(orders):
    """Dồn các đơn MOI lên đầu danh sách, giữ thứ tự giữa chúng, làm tại chỗ trong một lượt.
    r là chỉ số đọc, w là chỉ số ghi. Chỉ gán khi w != r.
    Sau hàm này orders[:w] là các đơn MOI; phần orders[w:] là dữ liệu cũ, phải được cắt bởi người gọi.
    Trả về (số đơn MOI, số lần gán thực sự)."""
    w = 0
    so_gan = 0
    for r in range(len(orders)):
        if orders[r][1] == "MOI":
            if w != r:
                orders[w] = orders[r]
                so_gan += 1
            w += 1
    return w, so_gan


def drop_cancelled(orders):
    """Bỏ mọi đơn HUY. Trả về số đơn đã bỏ."""
    so_moi, _ = compact(orders)
    bo = len(orders) - so_moi
    del orders[so_moi:]         # một lần cắt cuối danh sách
    return bo


def merge_duplicates(orders):
    """Gộp các đơn có mã trùng liền nhau, giữ đơn đầu mỗi nhóm. Trả về số đơn đã gộp.
    Chỉ so với đơn vừa giữ lại (orders[w-1]), nên A, B, A không bị gộp."""
    n = len(orders)
    if n == 0:
        return 0
    w = 1                                       # orders[0] luôn được giữ
    for r in range(1, n):
        if orders[r][0] != orders[w - 1][0]:    # khác mã với đơn vừa giữ: giữ lại
            if w != r:
                orders[w] = orders[r]
            w += 1
    bo = n - w
    del orders[w:]
    return bo


def reverse_in_place(orders):
    """Đảo thứ tự danh sách bằng hoán đổi hai chỉ số i, j. Không dùng reverse(), [::-1], reversed()."""
    i = 0
    j = len(orders) - 1
    while i < j:
        orders[i], orders[j] = orders[j], orders[i]
        i += 1
        j -= 1