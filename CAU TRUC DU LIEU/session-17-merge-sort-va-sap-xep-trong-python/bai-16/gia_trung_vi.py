"""Giá trung vị của tuyến từ hai kênh bán vé FUTA: hai giải pháp."""


def median_v1(a, b):
    """Trung vị của mọi giá trong hai list đã xếp tăng dần a, b (tổng số giá >= 1); không sửa a, b."""
    raise NotImplementedError


def median_v2(a, b):
    """Như median_v1 nhưng làm theo cách khác."""
    raise NotImplementedError


def median_line(a, b):
    """Dòng hiển thị giá trung vị, dùng giải pháp đã chọn."""
    raise NotImplementedError


if __name__ == "__main__":
    app = [250, 260, 290, 310]
    agency = [240, 275, 280]
    print(median_v1(app, agency), median_v2(app, agency), "|", median_line(app, agency))
    print(median_line(app, agency + [300]))
    print(median_line([], [270]), "|", median_line([], []))
    print("Dữ liệu gốc:", app, agency)
