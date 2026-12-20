def merge(left, right):
    # Trộn hai list đã xếp tăng dần thành list mới đã xếp (Lesson 01, đã kiểm thử).
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(a):
    # Trả về list mới gồm các giá của a xếp tăng dần; không sửa a.
    if len(a) == 1:
        return a[:]
    mid = len(a) // 2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid + 1:])
    return merge(left, right)


if __name__ == "__main__":
    prices = [290, 250, 310, 250, 275, 330, 265]
    ranking = merge_sort(prices)
    print("Giá theo thứ tự chuyến:", prices)
    print("Giá thấp đến cao:", ranking)
    print("Giá thấp nhất:", ranking[0], "| Số chuyến:", len(ranking))
    print("Tuyến chưa mở bán:", merge_sort([]))
