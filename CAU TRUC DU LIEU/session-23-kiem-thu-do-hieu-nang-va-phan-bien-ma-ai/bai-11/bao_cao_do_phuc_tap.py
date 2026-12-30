"""Lập báo cáo độ phức tạp từ bảng số đo của hai lời giải trên KiotViet."""

EXPECTED = {"O(1)": 1, "O(log n)": 1, "O(n)": 2, "O(n log n)": 2, "O(n²)": 4}


def ratios(rows):
    """Tỉ lệ thời gian của mỗi dòng so với dòng ngay trước; rows là list (n, mili giây)."""
    raise NotImplementedError


def doubling(rows):
    """True nếu bảng có ít nhất 3 dòng và mỗi kích thước gấp đúng hai lần kích thước trước."""
    raise NotImplementedError


def matches(theory, rows):
    """True nếu mọi tỉ lệ đều cách tỉ lệ kỳ vọng của theory không quá 30% tỉ lệ kỳ vọng."""
    raise NotImplementedError


def column(name, theory, memory, rows):
    """Sáu ô của một cột báo cáo: hàm, thời gian, bộ nhớ phụ, số đo, tỉ lệ, kết luận."""
    raise NotImplementedError


def report(title, brute, fast):
    """Các dòng Markdown của báo cáo một chức năng; brute và fast là bộ (tên hàm, lý thuyết, bộ nhớ phụ, rows)."""
    raise NotImplementedError


if __name__ == "__main__":
    pairs = [(1000, 1.954), (2000, 7.886), (4000, 32.055), (8000, 128.966)]
    by_set = [(1000, 0.045), (2000, 0.097), (4000, 0.189), (8000, 0.361)]
    for line in report("Lọc mã hàng lặp trong phiếu kiểm kho", ("unique_brute", "O(n²)", "O(1)", pairs), ("unique_fast", "O(n)", "O(n)", by_set)):
        print(line)
    print()
    scan = [(1000, 0.020), (2000, 0.041), (4000, 0.080)]
    for line in report("Tìm một mã hàng", ("find_scan", "O(n)", "O(1)", scan), ("find_bisect", "O(n)", "O(1)", [(1000, 0.004), (2000, 0.004), (4000, 0.005)])):
        print(line)
    print()
    print(column("find_scan", "O(n)", "O(1)", [(1000, 0.020), (3000, 0.061), (9000, 0.180)])[-1])
