def upper_position(times, t):
    # Chỉ số nhỏ nhất i có times[i] > t, hoặc len(times); times đã xếp tăng dần.
    lo = 0
    hi = len(times) - 1
    ket_qua = len(times)
    while lo < hi:
        mid = (lo + hi) // 2
        if times[mid] >= t:
            ket_qua = mid
            hi = mid - 1
        else:
            lo = mid + 1
    return ket_qua


def book(slots, time, code):
    # Chèn (time, code) vào lịch đã xếp theo giờ; cùng giờ thì đơn đặt sau đứng sau. Trả vị trí đã chèn.
    times = [s[0] for s in slots]
    i = upper_position(times, time)
    slots.insert(i, (time, code))
    return i


if __name__ == "__main__":
    slots = [("08:00", "GH101"), ("08:30", "GH102"), ("09:00", "GH103"), ("09:00", "GH104"), ("10:30", "GH105")]
    for time, code in [("09:00", "GH106"), ("07:30", "GH107"), ("11:00", "GH108"), ("10:30", "GH109")]:
        print("Đặt", code, "lúc", time, "-> vị trí", book(slots, time, code))
    print("Thứ tự lấy hàng:", ", ".join(code for _, code in slots))
