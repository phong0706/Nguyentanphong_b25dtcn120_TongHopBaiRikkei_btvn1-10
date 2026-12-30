def find_two_deposits(amounts, transfer):
    # Duyệt một lượt, nhớ các khoản đã gặp.
    # Trả ((i, j), số khoản đã xét) hoặc (None, số khoản đã xét).
    seen = []
    steps = 0
    for j in range(len(amounts)):
        steps += 1
        seen.append(amounts[j])
        need = transfer - amounts[j]
        if need in seen:
            return (seen.index(need), j), steps
    return None, steps


def report(amounts, transfer):
    # Dòng đối soát cho kế toán.
    orders, steps = find_two_deposits(amounts, transfer)
    if orders is None:
        return f"Chuyển khoản {transfer}: không khớp hai đơn nào, xét {steps} khoản"
    i, j = orders
    return f"Chuyển khoản {transfer}: đơn {i} và {j} ({amounts[i]} + {amounts[j]}), xét {steps} khoản"


if __name__ == "__main__":
    amounts = [900, 350, 1250, 600, 350, 800]
    for transfer in [1500, 1600, 700, 1800]:
        print(report(amounts, transfer))
    print(report([], 1500))
