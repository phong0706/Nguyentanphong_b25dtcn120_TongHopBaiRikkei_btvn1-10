"""Thu nhỏ bộ dữ liệu làm sai hàm đếm ngày đỉnh doanh số của Điện Máy Xanh: bỏ dần từng ngày mà bộ vẫn làm hàm sai."""


def make_log():
    """Có sẵn. Nhật ký các bộ doanh số theo ngày (triệu đồng) mà cửa hàng gửi về."""
    return [[12, 30, 18], [20, 35, 35, 28, 40, 22], [15, 15, 15], [50, 42, 42, 60, 60, 31, 44], []]


def peaks_brute(sales):
    """Có sẵn. Bản đối chứng (đúng): số ngày đỉnh, tức ngày có doanh số lớn hơn hẳn cả ngày liền trước và ngày liền sau."""
    count = 0
    for k in range(1, len(sales) - 1):
        if sales[k] > sales[k - 1] and sales[k] > sales[k + 1]:
            count += 1
    return count


def peaks_fast(sales):
    """Có sẵn. Bản đang chạy trong báo cáo tuần."""
    count, rising = 0, False
    for k in range(1, len(sales)):
        if sales[k] >= sales[k - 1]:
            rising = True
        else:
            if rising:
                count += 1
            rising = False
    return count


def parse_sales(text):
    """text dạng "20 35 35 28": trả list doanh số, mỗi số từ 0 đến 9999, tối đa 40 ngày; để trống là bộ rỗng."""
    raise NotImplementedError


def is_failing(fast, brute, case):
    """True khi fast và brute cho kết quả khác nhau trên case; mỗi hàm nhận một BẢN SAO của case."""
    raise NotImplementedError


def first_failing(fast, brute, cases):
    """Số thứ tự (từ 1) của bộ đầu tiên trong cases làm fast khác brute; không có thì None."""
    raise NotImplementedError


def shrink(case, fails):
    """Thu nhỏ case (bộ đang làm fails trả True): thử bỏ lần lượt từng vị trí từ trái sang phải; bộ sau khi bỏ vẫn làm fails trả True thì nhận bộ đó và quay lại vị trí đầu; dừng khi đi hết một lượt mà không bỏ được ngày nào. Trả (bộ nhỏ nhất, số lần gọi fails trên các bộ thử). Không sửa case; case không làm fails trả True thì báo lỗi."""
    raise NotImplementedError
