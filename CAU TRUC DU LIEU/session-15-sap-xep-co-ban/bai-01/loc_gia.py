def selection_sort(prices):
    # Sắp xếp tại chỗ list giá tăng dần bằng Selection sort.
    # Mỗi lượt: tìm vị trí giá nhỏ nhất của phần chưa xếp, đổi chỗ với phần tử đầu của phần đó.
    n = len(prices)
    for i in range(n - 1):
        min_index = 0
        for j in range(i + 1, n - 1):
            if prices[j] < prices[min_index]:
                min_index = j
        prices[i], prices[min_index] = prices[min_index], prices[i]


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75]
    ranking = prices.copy()
    selection_sort(ranking)
    print("Giá theo thứ tự đăng bán:", prices)
    print("Giá thấp đến cao:", ranking)
    print("3 giá thấp nhất:", ranking[:3])
