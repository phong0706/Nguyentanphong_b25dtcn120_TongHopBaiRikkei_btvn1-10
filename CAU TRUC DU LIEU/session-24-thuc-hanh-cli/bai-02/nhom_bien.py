"""Kiểm tra độ phủ nhóm biên của bảng test cho hàm tìm mức giá trong bảng giá đã xếp của Pharmacity."""
GROUPS = ["rỗng", "một phần tử", "trùng nhau", "ở đầu", "ở cuối", "không có"]


def make_cases():
    """Có sẵn. Bảng test ban đầu: list (bảng giá đã xếp tăng dần, mức giá cần tìm), đơn vị nghìn đồng."""
    return [([12, 25, 25, 40], 25), ([12, 25, 40], 25), ([12, 25, 40], 30)]


def parse_case(text):
    """text dạng "12 25 25 40 ; 25" (bảng giá, dấu chấm phẩy, mức giá cần tìm; bảng giá được để trống): trả (list giá, mức giá). Mỗi số từ 0 đến 999, tối đa 20 giá, bảng giá phải xếp tăng dần (cho phép bằng nhau)."""
    raise NotImplementedError


def groups_of(values, target):
    """Các nhóm biên mà dòng test (values, target) thuộc về, theo thứ tự trong GROUPS; không thuộc nhóm nào thì trả []."""
    raise NotImplementedError


def missing_groups(cases):
    """Các nhóm biên trong GROUPS chưa có dòng test nào, giữ thứ tự của GROUPS."""
    raise NotImplementedError


def remove_case(cases, text):
    """Xóa dòng test số text (đếm từ 1) khỏi cases; trả dòng đã xóa."""
    raise NotImplementedError
