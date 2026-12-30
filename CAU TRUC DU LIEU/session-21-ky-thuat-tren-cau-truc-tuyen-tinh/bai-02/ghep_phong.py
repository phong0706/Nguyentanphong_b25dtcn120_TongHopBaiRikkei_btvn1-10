def find_rooms(prices, budget):
    # Hai con trỏ trên prices đã xếp tăng dần.
    # Trả ((lo, hi), số bước) hoặc (None, số bước).
    lo = 0
    hi = len(prices) - 1
    steps = 0
    while lo <= hi:
        total = prices[lo] + prices[hi]
        if total == budget:
            return (lo, hi), steps
        steps += 1
        if total < budget:
            lo += 1
        else:
            hi -= 1
    return None, steps


def report(prices, budget):
    # Dòng thông báo cho điều phối viên đoàn.
    rooms, steps = find_rooms(prices, budget)
    if rooms is None:
        return f"Ngân sách {budget}: không có hai phòng nào, {steps} bước"
    lo, hi = rooms
    return f"Ngân sách {budget}: phòng {lo} và {hi} ({prices[lo]} + {prices[hi]}), {steps} bước"


if __name__ == "__main__":
    prices = [450, 520, 610, 700, 780, 890, 950]
    for budget in [1310, 1400, 1040, 2000, 800]:
        print(report(prices, budget))
    print(report([700], 1400))
    print(report([], 1400))
