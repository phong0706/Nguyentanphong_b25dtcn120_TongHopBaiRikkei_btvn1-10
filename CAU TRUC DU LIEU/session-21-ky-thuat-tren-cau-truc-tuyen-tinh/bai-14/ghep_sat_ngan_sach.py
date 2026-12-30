"""Ghép hai phòng có tổng giá lớn nhất không vượt ngân sách trên iVIVU: hai con trỏ, vét cạn để đối chiếu."""


def best_pair_brute(prices, budget):
    """Vét cạn: trả ((i, j), tổng) của cặp i < j có tổng lớn nhất không vượt budget (bằng tổng thì lấy cặp gặp trước); không có thì None."""
    raise NotImplementedError


def best_pair(sorted_prices, budget):
    """Hai con trỏ trên list đã xếp tăng dần: trả ((lo, hi), tổng) lớn nhất không vượt budget (bằng tổng thì lấy cặp có lo nhỏ nhất); không có thì None."""
    raise NotImplementedError


def best_line(sorted_prices, budget):
    """Dòng kết quả: "Ngân sách 1500: phòng 2 và 5 (610 + 890 = 1500), dư 0" hoặc "Ngân sách 900: không có hai phòng nào vừa"."""
    raise NotImplementedError


def answer_groups(prices, budgets):
    """Xếp một bản sao của prices một lần, rồi trả dòng kết quả cho từng ngân sách; không đổi list prices."""
    raise NotImplementedError


if __name__ == "__main__":
    prices = [700, 450, 950, 610, 520, 890, 780]
    for line in answer_groups(prices, [1500, 1450, 1000, 900, 5000]):
        print(line)
    print(best_pair([500, 500, 500], 1000), best_pair_brute([500, 500, 500], 1000))
    print(best_pair([700], 5000), best_pair([], 5000))
    print(prices[0])
