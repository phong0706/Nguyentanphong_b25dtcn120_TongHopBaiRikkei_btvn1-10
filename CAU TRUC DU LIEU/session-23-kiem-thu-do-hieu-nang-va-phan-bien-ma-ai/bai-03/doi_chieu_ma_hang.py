def unique_brute(codes):
    # Có sẵn. Bản đối chứng: bỏ mã lặp, giữ thứ tự quét đầu tiên; không sửa codes.
    result = []
    for code in codes:
        if code not in result:
            result.append(code)
    return result


def unique_fast(codes):
    # Có sẵn. Bản đang kiểm thử, còn lỗi: KHÔNG sửa hàm này.
    codes.sort()
    result = []
    for code in codes:
        if not result or code != result[-1]:
            result.append(code)
    return result


def unique_fixed(codes):
    # Có sẵn. Bản đã sửa: ghi nhớ mã đã gặp bằng tập hợp.
    seen = set()
    result = []
    for code in codes:
        if code not in seen:
            seen.add(code)
            result.append(code)
    return result


def compare(fast, brute, cases):
    # Trả (số thứ tự từ 1, bộ dữ liệu gốc) của bộ đầu tiên làm hai hàm khác nhau; không có thì None.
    for number, data in enumerate(cases):
        if fast(data) != brute(data):
            return number, data
    return None


def count_failures(fast, brute, cases):
    # Số bộ dữ liệu làm hai hàm cho kết quả khác nhau.
    count = 0
    for data in cases:
        if fast(data) != brute(data):
            count += 1
    return count


CASES = [[], [5], [3, 3, 3], [1, 2, 4], [4, 1, 4, 2], [2, 1]]

if __name__ == "__main__":
    print(compare(unique_fast, unique_brute, CASES))
    print(count_failures(unique_fast, unique_brute, CASES))
    print(compare(unique_fixed, unique_brute, CASES))
    print(count_failures(unique_fixed, unique_brute, CASES))
    print(CASES)
