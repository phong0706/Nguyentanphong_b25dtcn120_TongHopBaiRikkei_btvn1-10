"""Sổ kệ hàng của kho GHN: list mã luôn xếp tăng dần, thêm, bớt, đếm theo khoảng mã bằng bisect."""
from bisect import bisect_left, bisect_right


def normalize(code):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ hoa."""
    return code.strip().upper()


class ShelfIndex:
    """Danh sách mã kiện trên một kệ, luôn xếp tăng dần, không trùng."""

    def __init__(self):
        self.codes = []

    def add(self, code):
        """Thêm mã (đã chuẩn hóa) đúng vị trí; trả True nếu đã thêm, False nếu mã rỗng hoặc đã có."""
        raise NotImplementedError

    def remove(self, code):
        """Bớt mã khỏi kệ; trả True nếu đã bớt, False nếu không có."""
        raise NotImplementedError

    def contains(self, code):
        """True nếu mã có trên kệ."""
        raise NotImplementedError

    def rank(self, code):
        """Số mã trên kệ nhỏ hơn code (vị trí mã sẽ đứng nếu xếp vào kệ)."""
        raise NotImplementedError

    def count_range(self, first, last):
        """Số mã trong đoạn [first, last], gồm cả hai đầu; đoạn ngược trả thông báo."""
        raise NotImplementedError


if __name__ == "__main__":
    shelf = ShelfIndex()
    for code in ["GH10088", "gh10021", "GH10230", "GH10047", " GH10088 ", "", "GH10160"]:
        print("Thêm", repr(code), "->", shelf.add(code))
    print("Kệ:", shelf.codes)
    print("Bớt GH10047:", shelf.remove("GH10047"), "| bớt lại:", shelf.remove("GH10047"))
    print("Có gh10160?", shelf.contains("gh10160"), "| hạng GH10100:", shelf.rank("GH10100"))
    print("Đếm GH10021 – GH10160:", shelf.count_range("GH10021", "gh10160"))
    print("Đếm GH10200 – GH10100:", shelf.count_range("GH10200", "GH10100"))
