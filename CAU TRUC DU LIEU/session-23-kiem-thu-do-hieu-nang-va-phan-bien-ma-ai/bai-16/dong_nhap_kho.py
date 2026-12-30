"""Đọc phiếu nhập kho trên KiotViet và bảng test cho các dòng phải báo lỗi."""

MESSAGES = [
    "dòng phải có 3 cột",
    "mã hàng không hợp lệ",
    "số lượng phải là số nguyên",
    "số lượng phải lớn hơn 0",
    "đơn giá phải là số nguyên",
]

ERROR_CASES = []  # Viết bảng của bạn vào đây: mỗi dòng là (dòng phiếu, lời báo lỗi chờ đợi)


def parse_line(line):
    """Đọc dòng "mã;số lượng;đơn giá" thành (mã, số lượng, đơn giá); dòng sai thì báo ValueError với lời báo trong MESSAGES."""
    raise NotImplementedError


def read_receipt(lines):
    """Đọc cả phiếu: trả (list dòng hợp lệ đã đọc, list "dòng k: <lời báo lỗi>"); một dòng sai không làm dừng các dòng sau."""
    raise NotImplementedError


def check_error_table(cases):
    """List số thứ tự (từ 1) các dòng (line, text) KHÔNG đạt: parse_line không báo ValueError, hoặc lời báo khác text."""
    raise NotImplementedError


def coverage(cases):
    """Từ điển lời báo lỗi → số dòng của bảng chờ lời báo đó, đủ cả năm lời báo của MESSAGES."""
    raise NotImplementedError


if __name__ == "__main__":
    receipt = ["SP01;5;20", " sp07 ; 12 ; 0", "SP02;0;15", "SP3;4;10", "SP04;ba;10", "SP05;2", "SP06;3;x"]
    items, errors = read_receipt(receipt)
    print(items)
    for error in errors:
        print(error)
    print("Bảng lỗi của bạn:", len(ERROR_CASES), "dòng, không đạt:", check_error_table(ERROR_CASES))
    print(sorted(coverage(ERROR_CASES).values()))
