def merge_dem(left, right):
    # Trộn hai list đã xếp; trả về (list mới đã xếp, số phép so sánh hai phần tử dữ liệu).
    result = []
    i = 0
    j = 0
    dem = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            dem += 1
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result, dem


def merge_sort_dem(a):
    # Merge sort có đếm; trả về (list mới đã xếp, tổng số phép so sánh của mọi lần trộn).
    if len(a) <= 1:
        return a[:], 0
    mid = len(a) // 2
    left, dem_left = merge_sort_dem(a[:mid])
    right, dem_right = merge_sort_dem(a[mid:])
    merged, dem_merge = merge_dem(left, right)
    return merged, dem_left + dem_merge


if __name__ == "__main__":
    import random
    prices = [290, 250, 310, 250, 275]
    print("5 chuyến:", merge_sort_dem(prices))
    prev = 0
    for size in (1000, 2000, 4000):
        data = random.Random(17).sample(range(10 * size), size)
        dem = merge_sort_dem(data)[1]
        ratio = round(dem / prev, 2) if prev else "-"
        print("n =", size, "| so sánh:", dem, "| gấp:", ratio)
        prev = dem
