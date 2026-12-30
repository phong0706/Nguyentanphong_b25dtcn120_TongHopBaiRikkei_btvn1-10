def find_combo(prices, voucher):
    # Vét cạn: trả ((i, j), số cặp đã xét) hoặc (None, số cặp đã xét).
    pairs = 0
    for i in range(len(prices)):
        for j in range(i, len(prices)):
            pairs += 1
            if prices[i] + prices[j] == voucher:
                return (i, j), pairs
        return None, pairs


def report(prices, voucher):
    # Dòng thông báo cho khách: cặp dịch vụ dùng hết voucher, hoặc không có cặp nào.
    combo, pairs = find_combo(prices, voucher)
    if combo is None:
        return f"Voucher {voucher}: không có cặp nào, xét {pairs} cặp"
    i, j = combo
    return f"Voucher {voucher}: dịch vụ {i} và {j} ({prices[i]} + {prices[j]}), xét {pairs} cặp"


if __name__ == "__main__":
    prices = [150, 320, 480, 250, 600, 410]
    for voucher in [730, 1080, 960, 300, 2000]:
        print(report(prices, voucher))
    print(report([], 500))
