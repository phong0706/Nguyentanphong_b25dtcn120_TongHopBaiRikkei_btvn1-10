"""Bảng giờ khởi hành toàn mạng FUTA: gộp lịch của nhiều bến, hai giải pháp."""


def merge(left, right):
    """Có sẵn. Trộn hai list (giờ, mã bến) đã xếp theo giờ; cùng giờ thì phần tử của left trước; trả list mới."""
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i][0] <= right[j][0]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_schedules_v1(schedules):
    """Gộp mọi lịch bến (mỗi lịch đã xếp theo giờ) thành list mới đã xếp; cùng giờ thì bến đứng trước trong schedules trước."""
    raise NotImplementedError


def merge_schedules_v2(schedules):
    """Như merge_schedules_v1 nhưng làm theo cách khác."""
    raise NotImplementedError


def network_board(schedules):
    """Dòng tóm tắt bảng toàn mạng, dùng giải pháp đã chọn."""
    raise NotImplementedError


if __name__ == "__main__":
    schedules = [[("05:30", "MĐ"), ("09:15", "MĐ"), ("22:00", "MĐ")],
                 [("05:30", "MT"), ("13:00", "MT")],
                 [("07:00", "AS"), ("22:00", "AS"), ("23:30", "AS")]]
    v1, v2 = merge_schedules_v1(schedules), merge_schedules_v2(schedules)
    print(v1 == v2, "|", ", ".join(t + " " + s for t, s in v2))
    print(network_board(schedules))
    print(network_board([]), "|", network_board([[], []]))
