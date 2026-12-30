"""Bảng số đo thời gian của hàm tra cước Viettel: tính tỉ lệ khi kích thước gấp đôi, kết luận độ phức tạp và dự đoán thời gian."""


def make_rows():
    """Có sẵn. Số đo ban đầu: list (số thuê bao n, thời gian ms), n gấp đôi dần."""
    return [(1000, 2.1), (2000, 8.3), (4000, 33.5), (8000, 133.0)]


def show_time(ms):
    """Có sẵn. 850.0 -> "850.0 ms"; 8500.0 -> "8.5 giây"; 150000.0 -> "2.5 phút"."""
    if ms < 1000:
        return "%.1f ms" % ms
    if ms < 60000:
        return "%.1f giây" % (ms / 1000)
    return "%.1f phút" % (ms / 60000)


def parse_measure(text):
    """text dạng "16000 540.5" (n, thời gian ms; phần thập phân được viết dấu phẩy): trả (n, ms). n nguyên từ 1 đến 100000000; ms là số lớn hơn 0 và không quá 3600000."""
    raise NotImplementedError


def add_measure(rows, text):
    """Thêm một dòng số đo vào cuối rows; bảng đang có dòng thì n mới phải đúng bằng 2 lần n của dòng cuối. Trả dòng đã thêm."""
    raise NotImplementedError


def ratios(rows):
    """Tỉ lệ thời gian của mỗi dòng so với dòng ngay trước (bảng n dòng cho n - 1 tỉ lệ)."""
    raise NotImplementedError


def average_ratio(rows):
    """Trung bình cộng các tỉ lệ; bảng dưới 3 dòng thì báo lỗi."""
    raise NotImplementedError


def guess(ratio):
    """Kết luận theo tỉ lệ trung bình: dưới 1.5 là "O(1) hoặc O(log n)"; từ 1.5 đến dưới 3 là "O(n) hoặc O(n log n)"; từ 3 đến dưới 6 là "O(n²)"; từ 6 trở lên là "O(n³) hoặc lớn hơn"."""
    raise NotImplementedError


def spread(rows):
    """Độ chênh giữa tỉ lệ lớn nhất và tỉ lệ nhỏ nhất; bảng dưới 3 dòng thì báo lỗi như average_ratio."""
    raise NotImplementedError


def predict(rows, text):
    """Dự đoán thời gian ở kích thước text: phải bằng n của dòng cuối nhân 2, 4, 8, ... (gấp đôi j lần, j từ 1). Trả (n, số lần gấp đôi j, ms dự đoán) với ms = thời gian dòng cuối nhân (tỉ lệ trung bình) mũ j."""
    raise NotImplementedError
