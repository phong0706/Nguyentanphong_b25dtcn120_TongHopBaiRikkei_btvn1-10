"""Gộp danh sách khách của hai đại lý trên iVIVU (đã được kỹ sư sửa lỗi và tối ưu)."""

def chuan_hoa_ma(code):
    """Chuẩn hóa mã khách: bỏ khoảng trắng hai đầu, chuyển thành chữ hoa."""
    if not isinstance(code, str):
        return str(code).strip().upper()
    return code.strip().upper()

def merge_guests(first, second):
    """Gộp hai danh sách mã khách, bỏ mã trùng, giữ thứ tự xuất hiện đầu tiên, chuẩn hóa mã."""
    seen = set()
    result = []
    for code in first + second:
        normalized = chuan_hoa_ma(code)
        if normalized and normalized not in seen:
            seen.add(normalized)
            result.append(normalized)
    return result

def count_shared(first, second):
    """Số khách có mặt ở cả hai danh sách (sau khi chuẩn hóa)."""
    set1 = {chuan_hoa_ma(c) for c in first if str(c).strip()}
    set2 = {chuan_hoa_ma(c) for c in second if str(c).strip()}
    return len(set1.intersection(set2))

def summary(first, second):
    """Dòng tổng kết cho điều phối viên đoàn."""
    return f"Gộp: {len(merge_guests(first, second))} khách | Trùng giữa hai đại lý: {count_shared(first, second)}"

if __name__ == "__main__":
    first = ["KH07", "KH11", "KH20", "KH07"]
    second = ["KH11", "KH35", "KH20"]
    print(merge_guests(first, second))
    print(count_shared(first, second))
    print(summary(first, second))