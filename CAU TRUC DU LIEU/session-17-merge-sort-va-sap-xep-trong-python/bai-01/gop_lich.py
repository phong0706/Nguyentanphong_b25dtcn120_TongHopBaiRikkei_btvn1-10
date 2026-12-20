def merge(left, right):
    # Trộn hai list giờ khởi hành đã xếp tăng dần thành list mới đã xếp.
    # Cùng giờ thì chuyến của left (Bến xe Miền Đông) đứng trước.
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            i += 1
    result.extend(left[i:])
    return result


if __name__ == "__main__":
    mien_dong = ["05:30", "07:00", "09:15", "13:00"]
    quan_1 = ["06:00", "07:00", "10:30", "22:00"]
    all_trips = merge(mien_dong, quan_1)
    print("Bến xe Miền Đông:", mien_dong)
    print("Văn phòng Quận 1:", quan_1)
    print("Tất cả chuyến:", all_trips)
    print("Số chuyến:", len(all_trips))
