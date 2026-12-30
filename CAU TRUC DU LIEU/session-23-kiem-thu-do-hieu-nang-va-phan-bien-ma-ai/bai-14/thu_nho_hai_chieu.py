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
    raise NotImplementedError


def shrink_values(data, fails):
    """Giảm từng giá trị từ trái sang: thử lần lượt 0, 1, nửa giá trị, giá trị trừ 1; nhận ứng viên đầu tiên còn lộ lỗi rồi thử tiếp trên chính vị trí đó."""
    raise NotImplementedError


def minimal_case(data, fails):
    """Lặp shrink_list rồi shrink_values tới khi một lượt không đổi gì; bộ không lộ lỗi thì trả None."""
    raise NotImplementedError


def explain(data, fails):
    """Dòng báo cáo thu nhỏ."""
    raise NotImplementedError


if __name__ == "__main__":
    print(explain([12, 7, 9], average_wrong))
    print(explain([40, 100, 250, 100, 3], over_limit_wrong))
    print(explain([200, 30, 100, 90], counter_overflow))
    print(explain([10, 20, 30], average_wrong))
    print(shrink_list([200, 30, 100, 90], counter_overflow), shrink_values([200, 90], counter_overflow))
