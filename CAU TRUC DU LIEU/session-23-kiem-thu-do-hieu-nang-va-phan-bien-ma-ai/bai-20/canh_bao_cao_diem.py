"""Cảnh báo khoảng giờ cao điểm đặt phòng trên iVIVU bằng kỹ thuật cửa sổ trượt."""


def window_sums(counts, k):
    """Tính tổng của mọi cửa sổ k giờ liên tiếp bằng cửa sổ trượt."""
    if not counts or k <= 0 or k > len(counts):
        return []
    
    # Tính tổng cửa sổ đầu tiên
    current_sum = 0
    for i in range(k):
        current_sum += counts[i]
        
    result = [current_sum]
    
    # Trượt cửa sổ sang phải
    for i in range(k, len(counts)):
        current_sum = current_sum - counts[i - k] + counts[i]
        result.append(current_sum)
        
    return result


def hot_windows(counts, k, threshold):
    """Tìm các vị trí bắt đầu s của cửa sổ có tổng >= threshold, tăng dần."""
    sums = window_sums(counts, k)
    if not sums:
        return []
    
    result = []
    for s, total in enumerate(sums):
        if total >= threshold:
            result.append(s)
    return result


def merge_alerts(starts, k):
    """Gộp các cửa sổ cao điểm thành list các khoảng (giờ đầu, giờ cuối), tính cả hai đầu."""
    if not starts:
        return []
    
    intervals = []
    for s in starts:
        start_hour = s
        end_hour = s + k - 1
        intervals.append((start_hour, end_hour))
        
    merged = [intervals[0]]
    for current in intervals[1:]:
        prev_start, prev_end = merged[-1]
        curr_start, curr_end = current
        
        # Điều kiện gộp: chồng lên nhau hoặc nối liền nhau (curr_start <= prev_end + 1)
        if curr_start <= prev_end + 1:
            merged[-1] = (prev_start, max(prev_end, curr_end))
        else:
            merged.append(current)
            
    return merged


def alert_report(counts, k, threshold):
    """Tạo chuỗi báo cáo giờ cao điểm theo định dạng yêu cầu."""
    if k <= 0 or k > len(counts) or not counts:
        return f"Cửa sổ {k} giờ không hợp lệ"
    
    starts = hot_windows(counts, k, threshold)
    merged = merge_alerts(starts, k)
    
    if not merged:
        return f"Cao điểm ({k} giờ, ngưỡng {threshold}): không có"
    
    parts = []
    for start, end in merged:
        parts.append(f"{start}h-{end + 1}h")
    
    return f"Cao điểm ({k} giờ, ngưỡng {threshold}): " + ", ".join(parts)


if __name__ == "__main__":
    counts = [10, 6, 4, 6, 17, 46, 90, 148, 203, 231, 221, 177, 139, 114, 117, 131, 154, 182, 220, 228, 187, 109]
    print(counts)
    starts = hot_windows(counts, 3, 200)
    merged = merge_alerts(starts, 3)
    print(starts, merged)
    print(alert_report(counts, 3, 200))
    print(alert_report(counts, 3, 150))
    print(alert_report(counts, 3, 500) + " | " + alert_report(counts, 24, 900) + " | " + alert_report(counts, 25, 200) + " | " + alert_report(counts, 0, 200))
    print(merge_alerts([0, 1, 2, 3, 4, 5, 7, 8, 9], 3), merge_alerts([0, 4], 3), merge_alerts([], 3))