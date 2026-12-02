SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]


def make_staff():
    """Trả về bản sao độc lập của 5 nhân viên mẫu ban đầu."""
    return [member[:] for member in SAMPLE_STAFF]


def find_staff_index(staff, staff_code):
    """Tìm chỉ số của nhân viên theo mã (không phân biệt hoa thường), trả về -1 nếu không thấy."""
    if not isinstance(staff_code, str):
        return -1
    normalized_code = staff_code.strip().upper()
    for index, member in enumerate(staff):
        if member[0].strip().upper() == normalized_code:
            return index
    return -1


def rank_staff(staff):
    """
    Trả về danh sách nhân viên sắp xếp giảm dần theo doanh số.
    Nếu doanh số bằng nhau, giữ nguyên thứ tự xuất hiện trong bảng gốc.
    """
    return sorted(staff, key=lambda member: -member[2])


def add_sales(staff, staff_code, amount):
    """
    Cộng thêm doanh số (triệu đồng) cho nhân viên có mã staff_code.
    Ném ValueError nếu mã không tồn tại hoặc số tiền không phải số nguyên dương.
    """
    normalized_code = staff_code.strip().upper() if isinstance(staff_code, str) else ""
    target_index = find_staff_index(staff, normalized_code)

    if target_index == -1:
        raise ValueError(f"Không có nhân viên {normalized_code}")

    if isinstance(amount, bool) or not isinstance(amount, int) or amount <= 0:
        raise ValueError("Doanh số phải là số nguyên dương")

    staff[target_index][2] += amount
    return staff[target_index]


def remove_staff(staff, staff_code):
    """
    Xóa nhân viên có mã staff_code khỏi danh sách.
    Ném ValueError nếu mã không tồn tại.
    """
    normalized_code = staff_code.strip().upper() if isinstance(staff_code, str) else ""
    target_index = find_staff_index(staff, normalized_code)

    if target_index == -1:
        raise ValueError(f"Không có nhân viên {normalized_code}")

    return staff.pop(target_index)


def best_and_worst(staff):
    """
    Tìm đồng thời nhân viên có doanh số cao nhất và thấp nhất trong một vòng lặp duy nhất.
    Nếu bằng nhau, ưu tiên nhân viên đứng trước. Trả về (None, None) nếu bảng rỗng.
    """
    if not staff:
        return None, None

    best_member = staff[0]
    worst_member = staff[0]

    for index in range(1, len(staff)):
        current_member = staff[index]
        if current_member[2] > best_member[2]:
            best_member = current_member
        if current_member[2] < worst_member[2]:
            worst_member = current_member

    return best_member, worst_member


def count_kpi(staff, kpi_threshold):
    """
    Đếm số nhân viên có doanh số lớn hơn hoặc bằng ngưỡng KPI.
    Ném ValueError nếu ngưỡng KPI không phải số nguyên dương.
    """
    if (
        isinstance(kpi_threshold, bool)
        or not isinstance(kpi_threshold, int)
        or kpi_threshold <= 0
    ):
        raise ValueError("Ngưỡng KPI phải là số nguyên dương")

    passed_count = 0
    for member in staff:
        if member[2] >= kpi_threshold:
            passed_count += 1

    return passed_count


def average_sales(staff):
    """Tính doanh số trung bình của toàn bộ nhân viên; trả về 0.0 nếu bảng rỗng."""
    if not staff:
        return 0.0

    total_sales = 0
    for member in staff:
        total_sales += member[2]

    return total_sales / len(staff)