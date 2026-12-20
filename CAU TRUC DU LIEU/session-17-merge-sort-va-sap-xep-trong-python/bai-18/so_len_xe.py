"""Sổ lên xe điện tử FUTA: hợp nhất bản ghi quét vé của nhiều máy quét."""


def merge_two(left, right):
    """Có sẵn. Trộn hai list (thời điểm, mã vé) đã xếp theo thời điểm; cùng thời điểm thì left trước; trả list mới."""
    result, i, j = [], 0, 0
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


def merge_scans(sources):
    """Trộn k list bản ghi quét (mỗi list đã xếp theo thời điểm); cùng thời điểm thì máy đứng trước trong sources trước."""
    raise NotImplementedError


def boarding_report(sources, manifest):
    """Các dòng báo cáo lên xe của một chuyến; manifest là list mã vé đã bán theo thứ tự bán."""
    raise NotImplementedError


if __name__ == "__main__":
    door_front = [("21:40:05", "V101"), ("21:41:10", "V104"), ("21:44:00", "V101")]
    door_back = [("21:40:05", "V102"), ("21:42:30", "V909"), ("21:43:00", "V105")]
    conductor = [("21:41:10", "V103")]
    manifest = ["V101", "V102", "V103", "V104", "V105", "V106"]
    print("\n".join(boarding_report([door_front, door_back, conductor], manifest)))
    print(boarding_report([], ["V201"]), boarding_report([[], []], []))
