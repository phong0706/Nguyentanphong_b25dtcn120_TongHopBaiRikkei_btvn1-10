def make_menu():
    """Có sẵn: trả về thực đơn dạng {mã món: (tên, giá)}."""
    return {
        "TS01": ("Trà sữa Phúc Long", 55000),
        "TD02": ("Trà đào", 50000),
        "CF03": ("Cà phê sữa", 45000),
        "TV04": ("Trà vải", 50000),
        "MT05": ("Matcha đá xay", 65000),
    }


def dinh_dang_tien(so_tien):
    """Đổi số tiền thành chuỗi kiểu 55.000đ (dấu chấm ngăn cách hàng nghìn)."""
    return f"{so_tien:,}".replace(",", ".") + "đ"


def sell(menu, sales, ma_mon, so_ly):
    """Ghi một lần bán. Trả về (tên món, tổng số ly của món đó trong ca).
    Nếu lỗi thì ném ValueError và không thay đổi sales."""
    ma = ma_mon.strip().upper()          # Bẫy 1: 'td02' -> 'TD02'
    if ma not in menu:
        raise ValueError(f"Không có món {ma}")

    try:                                 # Bẫy 2: 0, 21, âm, thập phân, chữ, rỗng
        so = int(so_ly.strip())
    except ValueError:
        raise ValueError("Số ly phải từ 1 đến 20")
    if not 1 <= so <= 20:
        raise ValueError("Số ly phải từ 1 đến 20")

    # Đếm ngay khi bán: O(1), không duyệt thực đơn hay danh sách đã bán
    sales[ma] = sales.get(ma, 0) + so
    ten, _gia = menu[ma]
    return ten, sales[ma]


def shift_report(menu, sales):
    """Trả về danh sách dòng thống kê theo thứ tự thực đơn, dòng cuối là tổng doanh thu.
    Ca chưa bán gì thì chỉ có dòng 'Tổng doanh thu: 0đ'."""
    dong = []
    tong = 0
    for ma, (ten, gia) in menu.items():   # Bẫy 4 và thứ tự: duyệt theo thực đơn
        if ma in sales:
            so_ly = sales[ma]
            thanh_tien = so_ly * gia
            tong += thanh_tien
            dong.append(f"{ten}: {so_ly} ly, {dinh_dang_tien(thanh_tien)}")
    dong.append(f"Tổng doanh thu: {dinh_dang_tien(tong)}")
    return dong


def best_sellers(menu, sales):
    """Trả về (danh sách tên món bán chạy nhất theo thứ tự thực đơn, số ly).
    Nhiều món bằng nhau thì liệt kê hết. Ca chưa bán gì thì ném ValueError."""
    if not sales:                         # Bẫy 3
        raise ValueError("Ca này chưa bán món nào")
    cao_nhat = max(sales.values())
    ten_list = [menu[ma][0] for ma in menu if sales.get(ma) == cao_nhat]
    return ten_list, cao_nhat