from bisect import bisect_left


def has_code(codes, code):
    # Tìm nhị phân trên list đã xếp tăng dần: True nếu code có trong codes.
    i = bisect_left(codes, code)
    return i < len(codes) and codes[i] == code


def add_code(codes, code):
    # Thêm code vào list giao hôm nay. Trả True nếu đã thêm.
    codes.append(code)
    return True


if __name__ == "__main__":
    codes = ["GH10021", "GH10047", "GH10088", "GH10160"]
    for code in ["GH10052", "GH10199", "GH10047", "GH10005"]:
        print("Thêm", code, "->", add_code(codes, code))
    print("List giao:", codes)
    for code in ["GH10052", "GH10005", "GH10047", "GH10100"]:
        print("Có", code, "?", has_code(codes, code))
