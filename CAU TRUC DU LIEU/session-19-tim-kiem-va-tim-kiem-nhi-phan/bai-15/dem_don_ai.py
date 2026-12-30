"""Đếm số đơn theo khung giờ cho báo cáo bưu cục GHN (mã do trợ lý AI viết)."""


def lower(a, x):
    """Số phần tử của a (đã xếp tăng dần) nhỏ hơn x."""
    lo = 0
    hi = len(a) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] < x:
            lo = mid + 1
        else:
            hi = mid
    return lo


def upper(a, x):
    """Số phần tử của a (đã xếp tăng dần) nhỏ hơn hoặc bằng x."""
    lo = 0
    hi = len(a) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] <= x:
            lo = mid + 1
        else:
            hi = mid
    return lo


def count_between(times, start, end):
    """Số đơn có giờ tạo trong [start, end): gồm start, không gồm end."""
    return upper(times, end) - lower(times, start)


if __name__ == "__main__":
    times = ["07:05", "07:30", "08:45", "09:15", "10:40"]
    for start, end in [("07:00", "09:00"), ("09:00", "11:00"), ("07:30", "09:15")]:
        print(start, "-", end, ":", count_between(times, start, end))
