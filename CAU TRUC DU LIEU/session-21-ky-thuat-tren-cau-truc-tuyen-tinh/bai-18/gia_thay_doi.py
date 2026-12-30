"""Trả lời câu hỏi tổng tiền theo khoảng đêm khi giá phòng còn thay đổi trên iVIVU: mảng cộng dồn và chi phí cập nhật."""


def build_prefix(prices):
    """Mảng cộng dồn có số 0 ở đầu: prefix[i] là tổng i giá đầu tiên."""
    raise NotImplementedError


def range_sum(prefix, lo, hi):
    """Tổng giá các đêm từ lo đến hi (tính cả hai đầu) bằng một phép trừ; khoảng không hợp lệ trả None."""
    raise NotImplementedError


def update_price(prices, prefix, night, new_price):
    """Đổi giá một đêm và sửa mảng cộng dồn TẠI CHỖ từ vị trí night + 1 trở đi; trả số ô prefix đã sửa (0 nếu không hợp lệ hoặc giá không đổi)."""
    raise NotImplementedError


def answer_requests(prices, requests):
    """Xử lý lần lượt các yêu cầu ("sum", lo, hi) và ("set", night, price) trên BẢN SAO của prices; trả (danh sách kết quả, tổng số ô prefix đã sửa)."""
    raise NotImplementedError


def answer_requests_brute(prices, requests):
    """Bản đối chiếu không dùng mảng cộng dồn: "sum" cộng trực tiếp, "set" gán thẳng (kết quả của "set" là 1 nếu đổi được, 0 nếu không); trả danh sách kết quả."""
    raise NotImplementedError


if __name__ == "__main__":
    prices = [850, 850, 920, 1100, 1250, 1250, 900]
    prefix = build_prefix(prices)
    print(prefix)
    print(range_sum(prefix, 2, 4), range_sum(prefix, 0, 6), range_sum(prefix, 5, 3), range_sum(prefix, 4, 7))
    requests = [("sum", 2, 4), ("set", 3, 1300), ("sum", 2, 4), ("set", 6, 950), ("sum", 0, 6), ("set", 0, 850), ("set", 9, 500), ("sum", 6, 6)]
    print(answer_requests(prices, requests))
    print(answer_requests_brute(prices, requests))
    print(prices)
