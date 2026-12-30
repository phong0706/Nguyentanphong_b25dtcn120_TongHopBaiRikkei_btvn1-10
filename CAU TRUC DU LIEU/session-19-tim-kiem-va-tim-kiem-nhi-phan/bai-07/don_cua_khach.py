def insert_position(keys, target):
    # Vị trí chèn: chỉ số nhỏ nhất i có keys[i] >= target, hoặc len(keys); keys đã xếp tăng dần.
    lo = 0
    hi = len(keys) - 1
    ket_qua = len(keys)
    while lo <= hi:
        mid = (lo + hi) // 2
        if keys[mid] == target:
            return mid
        if keys[mid] > target:
            ket_qua = mid
            hi = mid - 1
        else:
            lo = mid + 1
    return ket_qua


def orders_of(orders, customer):
    # List mã đơn của khách, theo thứ tự trong orders (list (mã khách, mã đơn) đã xếp theo mã khách).
    keys = [o[0] for o in orders]
    i = insert_position(keys, customer)
    result = []
    while keys[i] == customer:
        result.append(orders[i][1])
        i += 1
    return result


if __name__ == "__main__":
    orders = [("KH01", "GH10021"), ("KH03", "GH10047"), ("KH03", "GH10052"), ("KH03", "GH10088"),
              ("KH05", "GH10113"), ("KH07", "GH10160"), ("KH07", "GH10194")]
    for customer in ["KH03", "KH01", "KH04", "KH07"]:
        print(customer, "->", orders_of(orders, customer))
