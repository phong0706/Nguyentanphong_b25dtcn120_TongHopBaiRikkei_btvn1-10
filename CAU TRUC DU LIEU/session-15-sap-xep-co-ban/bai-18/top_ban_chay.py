"""Bảng Top bán chạy cập nhật theo từng đơn trong ngày sale của Lazada."""


class TopSellers:
    def __init__(self, k):
        # Kiểm tra k; tự chọn các thuộc tính lưu tổng đã bán và danh sách dẫn đầu.
        raise NotImplementedError

    def record(self, code, qty):
        """Ghi một đơn: cộng qty vào tổng của code và cập nhật top; trả về thông báo."""
        raise NotImplementedError

    def top(self):
        """List dòng "1. SP0042: 37 đã bán" của các sản phẩm dẫn đầu."""
        raise NotImplementedError

    def rank(self, code):
        """Vị trí của code: trong top, ngoài top, hoặc chưa bán."""
        raise NotImplementedError


if __name__ == "__main__":
    board = TopSellers(3)
    for code, qty in (("SP101", 2), ("SP205", 5), ("SP330", 1), ("SP101", 4), ("SP412", 3),
                      ("SP330", 0), ("SP412", 2), ("SP205", -1)):
        print(board.record(code, qty))
    print("\n".join(board.top()))
    print(board.rank("SP330"), "|", board.rank("SP412"), "|", board.rank("SP999"))
    try:
        TopSellers(0)
    except ValueError as error:
        print(error)
