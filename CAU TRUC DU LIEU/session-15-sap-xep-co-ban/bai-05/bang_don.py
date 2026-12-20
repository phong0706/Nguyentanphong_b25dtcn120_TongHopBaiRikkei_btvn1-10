def delivery_board(codes, minutes):
    # Trả về (list mã, list phút) mới, xếp theo phút tăng dần bằng Selection sort.
    # codes[k] là mã đơn có thời gian giao dự kiến minutes[k].
    codes_out = codes.copy()
    minutes_out = minutes
    n = len(minutes_out)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if minutes_out[j] < minutes_out[min_index]:
                min_index = j
        minutes_out[i], minutes_out[min_index] = minutes_out[min_index], minutes_out[i]
    return codes_out, minutes_out


def summary(codes, minutes):
    # Dòng tóm tắt cho màn hình điểm giao: đơn gần nhất và đơn xa nhất.
    sorted_codes, sorted_minutes = delivery_board(codes, minutes)
    return "Gần nhất: %s (%d phút) | Xa nhất: %s (%d phút)" % (
        sorted_codes[0], sorted_minutes[0], sorted_codes[-1], sorted_minutes[-1])


if __name__ == "__main__":
    codes = ["LZ501", "LZ502", "LZ503", "LZ504", "LZ505"]
    minutes = [42, 18, 35, 12, 27]
    sorted_codes, sorted_minutes = delivery_board(codes, minutes)
    print("Thứ tự giao:", sorted_codes)
    print("Thời gian:  ", sorted_minutes)
    print("Dữ liệu gốc:", codes, minutes)
    print(summary(codes, minutes))
    print(summary([], []))
