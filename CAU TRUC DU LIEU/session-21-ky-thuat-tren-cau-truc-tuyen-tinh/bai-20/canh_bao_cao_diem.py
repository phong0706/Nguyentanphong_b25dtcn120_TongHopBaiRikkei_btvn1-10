"""Cảnh báo khoảng giờ cao điểm đặt phòng trên iVIVU: cửa sổ trượt cố định, gộp các cửa sổ vượt ngưỡng thành khoảng."""


def window_sums(counts, k):
    """Tổng của mọi cửa sổ k giờ liên tiếp bằng cửa sổ trượt; k không hợp lệ hoặc k > số giờ trả list rỗng."""
    raise NotImplementedError


def hot_windows(counts, k, threshold):
    """Vị trí bắt đầu của các cửa sổ k giờ có tổng lượt đặt >= threshold, theo thứ tự tăng dần."""
    raise NotImplementedError


def merge_alerts(starts, k):
    """Gộp các cửa sổ vượt ngưỡng chồng lên nhau hoặc nối liền nhau thành các khoảng (giờ đầu, giờ cuối), tính cả hai đầu."""
    raise NotImplementedError


def alert_report(counts, k, threshold):
    """Dòng cảnh báo: "Cao điểm (3 giờ, ngưỡng 200): 8h-12h, 18h-21h" hoặc "Cao điểm (3 giờ, ngưỡng 500): không có"; k không hợp lệ: "Cửa sổ 0 giờ không hợp lệ"."""
    raise NotImplementedError


if __name__ == "__main__":
    counts = [5, 3, 2, 1, 1, 4, 12, 30, 48, 70, 85, 76, 60, 41, 38, 35, 44, 52, 58, 72, 90, 66, 31, 12]
    print(window_sums(counts, 3))
    print(hot_windows(counts, 3, 200), merge_alerts(hot_windows(counts, 3, 200), 3))
    print(alert_report(counts, 3, 200))
    print(alert_report(counts, 3, 150))
    print(alert_report(counts, 3, 500), "|", alert_report(counts, 24, 900), "|", alert_report(counts, 25, 10), "|", alert_report(counts, 0, 10))
    print(merge_alerts([0, 3, 7], 3), merge_alerts([0, 4], 3), merge_alerts([], 3))
