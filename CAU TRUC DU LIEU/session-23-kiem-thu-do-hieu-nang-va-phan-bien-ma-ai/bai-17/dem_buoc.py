"""Đếm bước của ba cách tìm mã vạch lặp trên KiotViet, đọc tỉ lệ khi n gấp đôi."""


def dup_pairs(codes):
    """So từng cặp: trả (có mã lặp hay không, số phép so hai mã đã thực hiện); dừng ở cặp lặp đầu tiên."""
    raise NotImplementedError


def dup_sorted(codes):
    """Xếp một bản sao rồi so các cặp kề nhau: trả (có lặp, số phép so cặp kề); không đếm bước của việc xếp."""
    raise NotImplementedError


def dup_set(codes):
    """Ghi nhớ bằng tập hợp: trả (có lặp, số lần tra tập hợp); dừng ở mã lặp đầu tiên."""
    raise NotImplementedError


def steps_table(func, sizes):
    """Bảng (n, số bước) của func trên trường hợp xấu nhất list(range(n))."""
    raise NotImplementedError


def step_ratios(rows):
    """Tỉ lệ số bước của mỗi dòng so với dòng ngay trước; dòng trước có 0 bước thì bỏ qua tỉ lệ đó."""
    raise NotImplementedError


def guess(ratio):
    """Độ phức tạp phù hợp với tỉ lệ khi n gấp đôi."""
    raise NotImplementedError


def verdict(name, func, sizes):
    """Dòng nhận định: số bước ở từng kích thước, tỉ lệ cuối (2 chữ số thập phân) và độ phức tạp theo tỉ lệ cuối."""
    raise NotImplementedError


if __name__ == "__main__":
    print(dup_pairs(["A1", "B2", "A1", "C3"]), dup_sorted(["A1", "B2", "A1", "C3"]), dup_set(["A1", "B2", "A1", "C3"]))
    sizes = [1000, 2000, 4000, 8000]
    for name, func in [("so từng cặp", dup_pairs), ("xếp rồi so kề", dup_sorted), ("tập hợp", dup_set)]:
        print(verdict(name, func, sizes))
