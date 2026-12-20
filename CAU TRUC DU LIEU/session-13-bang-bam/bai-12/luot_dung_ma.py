"""Sổ lượt dùng mã khuyến mãi Xanh SM: mỗi mã có số lượt tối đa, mỗi khách chỉ dùng một mã một lần."""


def normalize(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, chữ in hoa."""
    return text.strip().upper()


class PromoBook:
    def __init__(self):
        pass   # tự chọn các thuộc tính lưu dữ liệu

    def add_code(self, code, max_uses):
        """Thêm mã với số lượt tối đa; trả dòng thông báo."""
        raise NotImplementedError

    def use(self, customer, code):
        """Khách dùng mã; trả dòng thông báo. Chỉ trừ lượt khi áp dụng thành công."""
        raise NotImplementedError

    def remaining(self, code):
        """Số lượt còn lại của mã; mã không có thì trả -1."""
        raise NotImplementedError


if __name__ == "__main__":
    book = PromoBook()
    print(book.add_code("XANH50", 2))
    print(book.add_code("xanh50 ", 5))
    print(book.add_code("SANBAY", 0))
    print(book.use("KH001", "XANH50"))
    print(book.use("kh001", " xanh50"))
    print(book.use("KH002", "XANH50"))
    print(book.use("KH003", "XANH50"))
    print(book.use("KH003", "TET2026"))
    print("Còn lại:", book.remaining("XANH50"), book.remaining("TET2026"))
