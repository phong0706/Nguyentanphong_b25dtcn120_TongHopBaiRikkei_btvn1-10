"""Bảng xếp hạng bưu tá GHN theo số đơn giao thành công: list (điểm, mã) luôn xếp tăng dần, cập nhật theo lô."""
from bisect import bisect_left, bisect_right


class Leaderboard:
    """Điểm từng bưu tá (dict) và list (điểm, mã) xếp tăng dần để tra hạng bằng bisect."""

    def __init__(self):
        self.score = {}
        self.entries = []

    def update(self, batch):
        """Cộng điểm theo lô (mã, số đơn tăng hoặc giảm); điểm không âm; trả số bưu tá đã đổi điểm."""
        raise NotImplementedError

    def rank(self, code):
        """Hạng của bưu tá: 1 + số bưu tá có điểm cao hơn hẳn; mã chưa có trả thông báo."""
        raise NotImplementedError

    def count_between(self, low, high):
        """Số bưu tá có điểm trong [low, high], gồm cả hai đầu; khoảng ngược trả 0."""
        raise NotImplementedError

    def top(self, k):
        """k bưu tá điểm cao nhất: điểm giảm dần, cùng điểm thì mã tăng dần; k không dương trả []."""
        raise NotImplementedError


if __name__ == "__main__":
    board = Leaderboard()
    print("Lô 1 đổi:", board.update([("BT07", 42), ("BT02", 35), ("BT11", 42), ("BT05", 40), ("BT09", 35)]))
    print("Top 3:", board.top(3))
    print("Lô 2 đổi:", board.update([("BT02", 7), ("BT11", -50), ("BT13", 42), ("BT05", 0)]))
    print("Bảng:", board.entries)
    for code in ["BT02", "BT07", "BT13", "BT11", "BT99"]:
        print("Hạng", code, ":", board.rank(code))
    print("Top 3:", board.top(3), "| top 0:", board.top(0))
    print("Điểm 35–42:", board.count_between(35, 42), "| khoảng ngược:", board.count_between(50, 10))
