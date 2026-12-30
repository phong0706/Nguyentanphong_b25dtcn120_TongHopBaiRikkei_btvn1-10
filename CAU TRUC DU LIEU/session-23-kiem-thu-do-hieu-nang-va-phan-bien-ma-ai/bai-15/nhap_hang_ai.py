"""Gợi ý k mặt hàng cần nhập trước trên KiotViet (mã do trợ lý AI viết)."""


def restock_list(stock, k):
    """k mã hàng có tồn ít nhất, tồn ít xếp trước; stock là list (mã, tồn)."""
    result = []
    for _ in range(k):
        lowest = min(stock, key=lambda item: item[1])
        result.append(lowest[0])
        stock.remove(lowest)
    return result


def restock_line(stock, k):
    """Dòng gợi ý nhập hàng cho chủ cửa hàng."""
    return "Cần nhập trước: " + ", ".join(restock_list(stock, k))


if __name__ == "__main__":
    stock = [("SP01", 9), ("SP02", 2), ("SP03", 5), ("SP04", 12)]
    print(restock_list(stock, 2))
    print(restock_line(stock, 3))
