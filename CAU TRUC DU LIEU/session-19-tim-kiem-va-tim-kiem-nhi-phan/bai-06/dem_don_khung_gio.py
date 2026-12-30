from bisect import bisect_left, bisect_right


def load_times(kho_a, kho_b):
    # Gộp hai list giờ tạo đơn (mỗi list đã xếp tăng dần).
    return kho_a + kho_b


def count_in_window(times, start, end):
    # Số đơn có giờ tạo trong khung [start, end): gồm start, không gồm end.
    if start > end:
        return f"Khung giờ không hợp lệ: {start} - {end}"
    return bisect_right(times, end) - bisect_left(times, start)


if __name__ == "__main__":
    kho_a = ["07:05", "07:40", "08:00", "09:15", "10:00"]
    kho_b = ["07:30", "08:00", "08:45", "10:00", "11:20"]
    times = load_times(kho_a, kho_b)
    print("Giờ tạo đơn:", times)
    total = 0
    for start, end in [("07:00", "08:00"), ("08:00", "10:00"), ("10:00", "12:00")]:
        count = count_in_window(times, start, end)
        total += count
        print(start, "-", end, ":", count, "đơn")
    print("Cộng ba khung:", total, "/", len(times))
    print(count_in_window(times, "10:00", "08:00"))
