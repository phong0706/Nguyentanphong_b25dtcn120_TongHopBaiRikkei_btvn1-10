"""Thu nhỏ bộ dữ liệu sai theo hai chiều (bỏ phần tử, giảm giá trị) cho các báo cáo bán hàng trên KiotViet."""


def average_wrong(sales):
    """Có sẵn. Lộ lỗi của hàm tính trung bình dùng phép chia lấy phần nguyên."""
    return len(sales) > 0 and sum(sales) // len(sales) != sum(sales) / len(sales)


def over_limit_wrong(sales):
    """Có sẵn. Lộ lỗi của hàm đếm ngày đạt chỉ tiêu 100 món viết nhầm >= thành >."""
    return sum(1 for value in sales if value > 100) != sum(1 for value in sales if value >= 100)


def counter_overflow(sales):
    """Có sẵn. Lộ lỗi của bộ đếm tổng chỉ chứa được tới 255."""
    return sum(sales) > 255


def shrink_list(data, fails):
    """Bỏ thử từng phần tử từ trái sang; bản ngắn hơn vẫn lộ lỗi thì giữ và xét lại từ đầu; trả list mới."""
    current = list(data)
    if not fails(current):
        return current
    changed = True
    while changed:
        changed = False
        for i in range(len(current)):
            candidate = current[:i] + current[i + 1:]
            if fails(candidate):
                current = candidate
                changed = True
                break
    return current


def shrink_values(data, fails):
    """Giảm từng giá trị từ trái sang: thử lần lượt 0, 1, nửa giá trị, giá trị trừ 1; nhận ứng viên đầu tiên còn lộ lỗi rồi thử tiếp trên chính vị trí đó."""
    current = list(data)
    if not fails(current):
        return current
    i = 0
    while i < len(current):
        val = current[i]
        if val <= 0:
            i += 1
            continue
        improved = False
        for candidate_val in (0, 1, val // 2, val - 1):
            if candidate_val < 0:
                continue
            if candidate_val >= val:
                continue
            temp = list(current)
            temp[i] = candidate_val
            if fails(temp):
                current = temp
                improved = True
                break
        if not improved:
            i += 1
    return current


def minimal_case(data, fails):
    """Lặp shrink_list rồi shrink_values tới khi một lượt không đổi gì; bộ không lộ lỗi thì trả None."""
    if not fails(data):
        return None
    current = list(data)
    while True:
        prev = list(current)
        current = shrink_list(current, fails)
        current = shrink_values(current, fails)
        if current == prev:
            break
    return current


def explain(data, fails):
    """Dòng báo cáo thu nhỏ."""
    small = minimal_case(data, fails)
    if small is None:
        return f"{data}: bộ này không làm lộ lỗi"
    return f"{data} → {small} ({len(small)} phần tử, tổng {sum(small)})"


if __name__ == "__main__":
    print(explain([12, 7, 9], average_wrong))
    print(explain([40, 100, 250, 100, 3], over_limit_wrong))
    print(explain([200, 30, 100, 90], counter_overflow))
    print(explain([10, 20, 30], average_wrong))
    print(shrink_list([200, 30, 100, 90], counter_overflow), shrink_values([200, 90], counter_overflow))