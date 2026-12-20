def merge(left, right):
    """Có sẵn. Trộn hai list đã xếp tăng dần thành list mới đã xếp (Lesson 01, đã kiểm thử)."""
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_all(schedules):
    # Trộn mọi list giờ đã xếp trong schedules thành một list mới đã xếp.
    result = schedules[0]
    for k in range(1, len(schedules) - 1):
        result = merge(result, schedules[k])
    return result


if __name__ == "__main__":
    mien_dong = ["05:30", "09:15", "22:00"]
    mien_tay = ["06:00", "13:00"]
    an_suong = ["07:00", "10:30", "23:00"]
    print("Ba bến:", merge_all([mien_dong, mien_tay, an_suong]))
    only = ["08:00", "20:00"]
    board = merge_all([only])
    board.append("21:00")  # bảng điện tử thêm chuyến tăng cường
    print("Một bến, sau khi bảng thêm chuyến:", only)
    print("Ngày nghỉ lễ:", merge_all([]))
