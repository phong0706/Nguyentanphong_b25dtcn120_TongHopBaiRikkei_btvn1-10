def ratios(rows):
    # Tỉ lệ thời gian của mỗi dòng so với dòng ngay trước; rows là list (n, mili giây), n gấp đôi dần.
    if len(rows) < 2:
        return []
    return [rows[k][1] / rows[k - 1][1] for k in range(1, len(rows))]


def guess(ratio):
    # Độ phức tạp phù hợp với tỉ lệ khi n gấp đôi.
    if ratio < 1.5:
        return "O(1) hoặc O(log n)"
    if ratio < 3:
        return "O(n) hoặc O(n log n)"
    return "O(n²)"


def verdict(rows):
    # Dòng nhận định cho báo cáo: các tỉ lệ làm tròn một chữ số và độ phức tạp theo tỉ lệ cuối.
    if len(rows) < 2:
        return "chưa đủ số đo (cần ít nhất 2 kích thước)"
    values = ratios(rows)
    shown = [round(value, 1) for value in values]
    return f"tỉ lệ {shown} → {guess(values[-1])}"


if __name__ == "__main__":
    scan = [(1000, 0.020), (2000, 0.041), (4000, 0.080), (8000, 0.163)]
    pairs = [(1000, 1.95), (2000, 7.89), (4000, 32.06), (8000, 128.97)]
    bisect_rows = [(1000, 0.0004), (2000, 0.0004), (4000, 0.0005), (8000, 0.0005)]
    print("quét tuần tự :", verdict(scan))
    print("so từng cặp  :", verdict(pairs))
    print("tìm nhị phân :", verdict(bisect_rows))
    print("mới đo một cỡ:", verdict([(1000, 0.5)]))