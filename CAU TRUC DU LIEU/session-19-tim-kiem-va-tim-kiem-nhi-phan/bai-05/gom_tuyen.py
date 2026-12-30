def find_route(routes, route):
    # Tìm nhị phân mã tuyến trong list mã tuyến đã xếp tăng dần; trả vị trí hoặc None.
    lo = 0
    hi = len(routes) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if routes[mid] == route:
            return mid
        elif routes[mid] < route:
            lo = mid
        else:
            hi = mid
    return None


if __name__ == "__main__":
    routes = ["BT-02", "Q1-01", "Q1-07", "Q3-02", "TD-05", "TD-11"]
    for route in ["Q1-07", "BT-02", "Q1-01", "TD-11", "Q2-04", "AA-00"]:
        print("Tuyến", route, "->", find_route(routes, route))
