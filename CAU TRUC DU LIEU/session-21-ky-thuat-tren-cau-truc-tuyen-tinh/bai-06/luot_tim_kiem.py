def window_sums(counts, k):
    # Tổng của mọi cửa sổ k giờ liên tiếp.
    total = sum(counts[:k])
    result = [total]
    for i in range(k, len(counts)):
        total += counts[i]
        result.append(total)
    return result


def moving_average(counts, k):
    # Trung bình trượt: mỗi tổng cửa sổ chia cho k.
    return [total / k for total in window_sums(counts, k)]


def average_line(counts, k):
    # Dòng số liệu cho biểu đồ, mỗi giá trị một chữ số thập phân.
    averages = moving_average(counts, k)
    if not averages:
        return f"TB {k} giờ: (không đủ dữ liệu)"
    return f"TB {k} giờ: " + " ".join(f"{value:.1f}" for value in averages)


if __name__ == "__main__":
    counts = [40, 55, 70, 120, 90, 60, 30, 85]
    for k in [3, 1, 8, 9]:
        print(average_line(counts, k))
    try:
        print(average_line(counts, 0))
    except ValueError as error:
        print("Lỗi:", error)
