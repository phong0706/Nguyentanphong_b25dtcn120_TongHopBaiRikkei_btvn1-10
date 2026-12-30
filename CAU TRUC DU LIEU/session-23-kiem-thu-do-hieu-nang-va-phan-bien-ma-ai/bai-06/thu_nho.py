def revenue_brute(amounts):
    # Có sẵn. Bản đối chứng: tổng doanh thu của ca là tổng mọi hóa đơn.
    total = 0
    for amount in amounts:
        total += amount
    return total


def revenue_fast(amounts):
    # Có sẵn. Bản đang kiểm thử, còn lỗi: KHÔNG sửa hàm này.
    return sum(set(amounts))


def fails(amounts):
    # Có sẵn. True nếu bộ hóa đơn này làm hai hàm cho kết quả khác nhau.
    return revenue_fast(amounts) != revenue_brute(amounts)


def shrink(data, fails):
    # Thu nhỏ list data: bỏ thử từng phần tử từ trái sang; bản ngắn hơn vẫn lộ lỗi thì giữ và làm lại từ đầu.
    data = list(data)  # Không sửa list của người gọi
    changed = True
    while changed:
        changed = False
        for k in range(len(data)):
            smaller = data[:k] + data[k + 1:]
            if fails(smaller):
                data = smaller
                changed = True
                break  # Quay lại từ đầu sau khi tìm thấy phần tử có thể bỏ
    return data


def shrink_report(data, fails):
    # Dòng báo cáo thu nhỏ; bộ không làm lộ lỗi thì báo rõ.
    if not fails(data):
        return f"{data}: bộ này không làm lộ lỗi"
    small = shrink(data, fails)
    return f"{data} → {small} (bỏ {len(data) - len(small)} phần tử)"


if __name__ == "__main__":
    shift = [120, 85, 120, 60, 85, 300]
    print(shrink(shift, fails))
    print(shrink_report(shift, fails))
    print(shrink_report([55, 55, 70, 70], fails))
    print(shrink_report([0, 40, 0], fails))
    print(shift)