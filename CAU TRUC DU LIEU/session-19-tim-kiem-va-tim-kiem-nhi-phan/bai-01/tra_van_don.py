def find_order(codes, code):
    # Tìm code trong list mã vận đơn đã xếp tăng dần.
    # Trả (vị trí hoặc None, số lần xét codes[mid]).
    lo = 0
    hi = len(codes) - 1
    steps = 0
    while lo < hi:
        mid = (lo + hi) // 2
        if codes[mid] == code:
            return mid, steps
        steps += 1
        if codes[mid] < code:
            lo = mid + 1
        else:
            hi = mid - 1
    return None, steps


def report(codes, code):
    # Dòng nhật ký tra cứu: "<mã>: vị trí <i>, <s> bước" hoặc "<mã>: không có, <s> bước".
    index, steps = find_order(codes, code)
    if index is None:
        return f"{code}: không có, {steps} bước"
    return f"{code}: vị trí {index}, {steps} bước"


if __name__ == "__main__":
    codes = ["GH10021", "GH10047", "GH10052", "GH10088", "GH10113", "GH10160", "GH10194", "GH10230"]
    for code in ["GH10088", "GH10021", "GH10230", "GH10100"]:
        print(report(codes, code))
    print(report([], "GH10021"))
