def count_out_of_order(prices):
    # Số cặp kề nhau sai thứ tự (phần tử trước LỚN HƠN phần tử sau); giá bằng nhau không tính.
    count = 0
    for k in range(len(prices)):
        if prices[k] >= prices[k + 1]:
            count += 1
    return count


def choose_algorithm(prices):
    # Gợi ý cách xếp theo mức độ lệch của list (Lesson 04).
    bad = count_out_of_order(prices)
    if bad == len(prices) - 1:
        return "Xếp ngược: đảo list"
    if bad == 0:
        return "Đã xếp: không cần xếp"
    if bad <= 2:
        return "Gần xếp xong: Insertion sort"
    return "Xáo trộn: sorted()"


if __name__ == "__main__":
    lists = [[75, 99, 99, 129, 149], [75, 129, 99, 149, 199], [459, 389, 259, 149, 99],
             [259, 99, 389, 149, 459, 129], [120], []]
    for prices in lists:
        print(prices, "->", count_out_of_order(prices), "|", choose_algorithm(prices))
