"""Tra cứu mã sản phẩm trong kho trang sức PNJ: danh sách luôn xếp theo mã, tra và thêm bằng tìm kiếm nhị phân tự viết."""

import re


def make_stock():
    """Có sẵn. Dữ liệu mẫu: list các cặp (mã sản phẩm, tên) đã xếp tăng dần theo mã."""
    return [("PNJ1003", "Nhẫn vàng 18K"), ("PNJ1008", "Dây chuyền bạc"), ("PNJ1012", "Bông tai kim cương"),
            ("PNJ1017", "Lắc tay vàng trắng"), ("PNJ1021", "Mặt dây ngọc trai"), ("PNJ1026", "Nhẫn cưới 14K"),
            ("PNJ1030", "Vòng tay bạc")]


def check_code(code):
    """Mã dạng PNJ và 4 chữ số (không phân biệt hoa thường); trả mã viết hoa."""
    if not isinstance(code, str):
        raise ValueError("Mã sản phẩm phải có dạng PNJ và 4 chữ số")
    cleaned = code.strip().upper()
    # Kiểm tra khớp đúng định dạng PNJ và 4 chữ số
    if not re.fullmatch(r"PNJ\d{4}", cleaned):
        raise ValueError("Mã sản phẩm phải có dạng PNJ và 4 chữ số")
    return cleaned


def find_item(items, code):
    """Tìm kiếm nhị phân theo mã trên items đã xếp; trả (vị trí hoặc None, số lần xét items[mid]).

    Tự viết trên đoạn đóng [lo, hi]; không dùng bisect, in, index(); không sửa items.
    """
    normalized_code = code.strip().upper() if isinstance(code, str) else code
    lo = 0
    hi = len(items) - 1
    steps = 0

    while lo <= hi:
        mid = (lo + hi) // 2
        steps += 1
        current_code = items[mid][0]
        if current_code == normalized_code:
            return mid, steps
        elif current_code < normalized_code:
            lo = mid + 1
        else:
            hi = mid - 1

    return None, steps


def insert_position(items, code):
    """Vị trí đầu tiên i có items[i][0] >= code (len(items) nếu code lớn hơn mọi mã). Tự viết, không dùng bisect."""
    normalized_code = code.strip().upper() if isinstance(code, str) else code
    lo = 0
    hi = len(items)
    ans = len(items)

    while lo < hi:
        mid = (lo + hi) // 2
        if items[mid][0] >= normalized_code:
            ans = mid
            hi = mid
            if lo == mid:
                break
        else:
            lo = mid + 1
            if lo == hi:
                # Kiểm tra lại biên
                if lo < len(items) and items[lo][0] >= normalized_code:
                    ans = lo
                break
    
    # Duyệt tuyến tính nhẹ hoặc dùng tìm kiếm nhị phân chuẩn tìm lower_bound
    # Cài đặt lower_bound nhị phân chuẩn trực quan và chính xác tuyệt đối:
    lo = 0
    hi = len(items)
    while lo < hi:
        mid = (lo + hi) // 2
        if items[mid][0] < normalized_code:
            lo = mid + 1
        else:
            hi = mid
    return lo


def add_item(items, code, name):
    """Thêm sản phẩm vào đúng chỗ để items vẫn xếp theo mã; trả (mã chuẩn hóa, vị trí đã chèn)."""
    # 1. Kiểm tra mã hợp lệ
    std_code = check_code(code)

    # 2. Kiểm tra tên hợp lệ (1 đến 30 ký tự, tính cả khoảng trắng hoặc kiểm tra strip tùy nghiệp vụ đề bài)
    if not isinstance(name, str) or not (1 <= len(name) <= 30):
        raise ValueError("Tên sản phẩm phải có từ 1 đến 30 ký tự")

    # 3. Kiểm tra mã đã tồn tại chưa
    pos, _ = find_item(items, std_code)
    if pos is not None:
        raise ValueError(f"Mã sản phẩm đã có: {std_code}")

    # 4. Tìm vị trí chèn và thêm vào kho
    ins_pos = insert_position(items, std_code)
    items.insert(ins_pos, (std_code, name))
    return std_code, ins_pos