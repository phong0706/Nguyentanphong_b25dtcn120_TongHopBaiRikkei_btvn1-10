def find_hash(prices, budget):
    # Hàm cần kiểm tra thứ nhất: duyệt một lượt với từ điển.
    seen = {}
    for j in range(len(prices)):
        need = budget - prices[j]
        if need in seen:
            return seen[need], j
        seen[prices[j]] = j
    return None


def adjacent_only(prices, budget):
    # Hàm cần kiểm tra thứ hai: chỉ xét hai giá đứng kề nhau.
    for i in range(len(prices) - 1):
        if prices[i] + prices[i + 1] == budget:
            return i, i + 1
    return None


def brute(prices, budget):
    # Bản đối chiếu vét cạn: trả (i, j) đầu tiên có tổng bằng budget, hoặc None.
    for i in range(len(prices)):
        for j in range(i, len(prices)):
            if prices[i] + prices[j] == budget:
                return i, j
    return None


def is_valid(prices, budget, result):
    # True nếu result là một đáp án đúng.
    return result == brute(prices, budget)


def cross_check(func, cases):
    # Trả list số thứ tự (từ 1) của các bộ mà func trả kết quả không hợp lệ.
    wrong = []
    for k in range(len(cases)):
        prices, budget = cases[k]
        if not is_valid(prices, budget, func(prices, budget)):
            wrong.append(k + 1)
    return wrong


def summary(name, wrong):
    # Dòng tổng kết cho một hàm.
    if not wrong:
        return f"{name}: đạt mọi bộ"
    return f"{name}: sai ở bộ " + ", ".join(str(k) for k in wrong)


if __name__ == "__main__":
    cases = [([], 500), ([480], 960), ([480, 480], 960), ([150, 320, 480, 250, 600, 410], 730),
             ([400, 100, 500, 200], 600), ([100, 500, 300, 400], 500)]
    print(summary("find_hash", cross_check(find_hash, cases)))
    print(summary("adjacent_only", cross_check(adjacent_only, cases)))
