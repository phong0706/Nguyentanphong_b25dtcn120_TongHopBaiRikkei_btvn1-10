# ghe_cgv.py - Logic nghiệp vụ cho sơ đồ ghế CGV.
# Các hàm này KHÔNG gọi input() hay print(); lỗi được báo bằng ValueError.


def make_hall(so_hang, so_ghe, da_dat=None):
    """Tạo phòng với mỗi hàng là một list riêng. da_dat: danh sách tên ghế như ['A3', 'C5']."""
    hall = [["."] * so_ghe for _ in range(so_hang)]  # list comprehension: không dùng phép nhân list
    for ten in (da_dat or []):
        hang, cot = parse_seat(ten, so_hang, so_ghe)
        hall[hang][cot] = "X"
    return hall


def parse_seat(ten_ghe, so_hang, so_ghe):
    """Đổi tên ghế như 'C5' thành (chỉ số hàng, chỉ số cột) bắt đầu từ 0."""
    s = ten_ghe.strip().upper()
    if len(s) < 2 or not s[0].isalpha() or not s[1:].isdigit():
        raise ValueError("Lỗi: Ghế không hợp lệ")
    hang = ord(s[0]) - ord("A")       # 'A' -> 0, 'C' -> 2
    so = int(s[1:])                   # số ghế, bắt đầu từ 1
    if not (0 <= hang < so_hang) or not (1 <= so <= so_ghe):
        raise ValueError("Lỗi: Ghế ngoài phòng chiếu")
    return hang, so - 1               # đổi số ghế 1-based sang chỉ số cột 0-based


def book(hall, ten_ghe):
    """Đặt ghế. Báo lỗi nếu ghế đã có người đặt."""
    hang, cot = parse_seat(ten_ghe, len(hall), len(hall[0]))
    if hall[hang][cot] == "X":
        raise ValueError(f"Lỗi: Ghế {ten_ghe.strip().upper()} đã có người đặt")
    hall[hang][cot] = "X"


def cancel(hall, ten_ghe):
    """Hủy ghế. Báo lỗi nếu ghế chưa được đặt."""
    hang, cot = parse_seat(ten_ghe, len(hall), len(hall[0]))
    if hall[hang][cot] == ".":
        raise ValueError(f"Lỗi: Ghế {ten_ghe.strip().upper()} chưa được đặt")
    hall[hang][cot] = "."


def free_count(hall):
    """Đếm số ghế trống trên toàn phòng. Độ phức tạp O(R*C)."""
    return sum(row.count(".") for row in hall)


def find_block(hall, k):
    """Tìm khối k ghế trống liền nhau, duyệt hàng A trước, trái sang phải.
    Trả về (ghế đầu, ghế cuối) dạng 'A5', 'A7', hoặc None nếu không có."""
    for r, row in enumerate(hall):
        ten_hang = chr(ord("A") + r)
        dem = 0                               # số ghế trống liên tiếp đang đếm
        for c, o in enumerate(row):
            if o == ".":
                dem += 1
                if dem == k:                  # đủ k ghế: khối kết thúc tại cột c
                    dau = c - k + 2           # số ghế (1-based) của ghế đầu khối
                    cuoi = c + 1              # số ghế (1-based) của ghế cuối khối
                    return f"{ten_hang}{dau}", f"{ten_hang}{cuoi}"
            else:
                dem = 0                       # gặp ghế đã đặt: đếm lại từ đầu
    return None