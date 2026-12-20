"""Bảng xếp hạng shop theo điểm đánh giá trên Lazada."""


def normalize(code):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ hoa."""
    return code.strip().upper()


def is_valid_code(code):
    """Có sẵn. Mã shop hợp lệ: SL và đúng 3 chữ số, ví dụ SL101."""
    return len(code) == 5 and code[:2] == "SL" and code[2:].isdigit()


class SellerRanking:
    def __init__(self):
        # Tự chọn các thuộc tính lưu bảng xếp hạng (không dùng sort(), sorted()).
        pass

    def add(self, code, rating):
        """Thêm shop mới với điểm rating (0 đến 5); trả về thông báo."""
        raise NotImplementedError

    def update(self, code, rating):
        """Đổi điểm của shop đã có, giữ bảng đúng thứ tự; trả về thông báo."""
        raise NotImplementedError

    def top(self, k):
        """List k dòng đầu bảng dạng "1. SL103 4.9 sao"; k <= 0 trả về []."""
        raise NotImplementedError

    def rank_of(self, code):
        """Thông báo hạng của shop dạng "SL103 đứng thứ 2/4"."""
        raise NotImplementedError


if __name__ == "__main__":
    ranking = SellerRanking()
    for code, rating in (("SL101", 4.6), ("SL102", 4.9), (" sl103 ", 4.6), ("SL1A4", 4.0),
                         ("SL104", 5.3), ("SL101", 3.0), ("SL105", 3.8)):
        print(ranking.add(code, rating))
    print("\n".join(ranking.top(3)))
    print(ranking.update("SL105", 4.95))
    print(ranking.update("SL999", 4.0))
    print(ranking.rank_of("sl103"), "|", ranking.rank_of("SL105"))
    print(ranking.top(0), len(ranking.top(10)))
