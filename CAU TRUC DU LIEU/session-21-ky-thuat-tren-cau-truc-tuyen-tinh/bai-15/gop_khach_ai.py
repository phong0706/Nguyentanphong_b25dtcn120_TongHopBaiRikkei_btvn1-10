"""Gộp danh sách khách của hai đại lý cho một đoàn trên iVIVU (mã do trợ lý AI viết)."""


def merge_guests(first, second):
    """Gộp hai danh sách mã khách, bỏ mã trùng, giữ thứ tự xuất hiện đầu tiên."""
    result = []
    for code in first + second:
        if code not in result:
            result.append(code)
    return result


def count_shared(first, second):
    """Số khách có mặt ở cả hai danh sách."""
    count = 0
    for code in first:
        if code in second:
            count += 1
    return count


def summary(first, second):
    """Dòng tổng kết cho điều phối viên đoàn."""
    return f"Gộp: {len(merge_guests(first, second))} khách | Trùng giữa hai đại lý: {count_shared(first, second)}"


if __name__ == "__main__":
    first = ["KH07", "KH11", "KH20", "KH07"]
    second = ["KH11", "KH35", "KH20"]
    print(merge_guests(first, second))
    print(count_shared(first, second))
    print(summary(first, second))
