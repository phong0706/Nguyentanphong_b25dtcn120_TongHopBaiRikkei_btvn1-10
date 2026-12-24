def merge_sort_by(a, key):
    # Merge sort ổn định theo hàm key; trả list mới, không sửa a.
    if len(a) <= 1:
        return a[:]
    mid = len(a) // 2
    left = merge_sort_by(a[:mid], key)
    right = merge_sort_by(a[mid:], key)
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def cheapest(trips, k):
    # Mã của k chuyến rẻ nhất; cùng giá thì chuyến sớm trước; k <= 0 trả về [].
    if k <= 0:
        return []
    ranked = merge_sort_by(trips, lambda t: t[1])
    return [t[2] for t in ranked[:k]]


if __name__ == "__main__":
    # (giờ khởi hành, giá nghìn đồng, mã chuyến), theo thứ tự giờ trong ngày
    trips = [("05:30", 250, "FT101"), ("06:30", 290, "FT108"), ("07:00", 310, "FT102"),
             ("09:15", 250, "FT103"), ("10:00", 275, "FT110"), ("13:00", 290, "FT105")]
    print("Ba chuyến rẻ nhất:", cheapest(trips, 3))
    print("Hai chuyến rẻ nhất:", cheapest(trips, 2))
    print("Khách nhập -1:", cheapest(trips, -1))
    print("Khách nhập 10:", len(cheapest(trips, 10)), "chuyến")