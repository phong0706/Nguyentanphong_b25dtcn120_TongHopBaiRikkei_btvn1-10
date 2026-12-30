"""Gợi ý combo hai món quà vừa đúng ngân sách của chuỗi mẹ và bé Con Cưng: bản cũ thử mọi cặp, bản mới dùng chỉ mục bảng băm."""
import random
import timeit
from bisect import bisect_right


def make_items():
    """Có sẵn. Các món quà (mã, tên, giá nghìn đồng) theo thứ tự trưng bày, CHƯA xếp theo giá."""
    return [("CC01", "Bình sữa", 180), ("CC02", "Yếm ăn", 60), ("CC03", "Gấu bông", 240), ("CC04", "Khăn sữa", 60),
            ("CC05", "Xe đẩy mini", 420), ("CC06", "Bộ xếp hình", 180), ("CC07", "Tất sơ sinh", 45), ("CC08", "Sách vải", 120),
            ("CC09", "Lục lạc", 60)]


def check_budget(text):
    """Có sẵn. Ngân sách (nghìn đồng) là số nguyên từ 1 đến 100000; trả int."""
    t = text.strip()
    if not t.isdigit() or not 1 <= int(t) <= 100000:
        raise ValueError("Ngân sách phải là số nguyên từ 1 đến 100000")
    return int(t)


def slow_combo(items, budget):
    """Có sẵn. Bản cũ: thử mọi cặp vị trí i < j theo thứ tự (i nhỏ trước, rồi j nhỏ trước); trả (i, j) đầu tiên có tổng giá bằng budget, hoặc None."""
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i][2] + items[j][2] == budget:
                return i, j
    return None


def slow_many(items, budgets):
    """Có sẵn. Bản cũ: kết quả slow_combo cho từng ngân sách."""
    return [slow_combo(items, budget) for budget in budgets]


def build_index(items):
    """Chỉ mục: từ điển giá -> list các vị trí có giá đó, theo thứ tự tăng dần."""
    raise NotImplementedError


def fast_combo(items, index, budget):
    """Bản mới: trả ĐÚNG cặp (i, j) mà slow_combo trả (i nhỏ nhất, rồi j nhỏ nhất), dùng chỉ mục; không thử mọi cặp."""
    raise NotImplementedError


def fast_many(items, budgets):
    """Bản mới: cùng kết quả với slow_many; chỉ mục chỉ dựng MỘT lần cho cả loạt ngân sách."""
    raise NotImplementedError


def add_item(items, index, name, price_text):
    """Thêm món quà vào cuối items (mã tự sinh CC và số thứ tự hai chữ số) và cập nhật index tại chỗ; trả bộ (mã, tên, giá)."""
    raise NotImplementedError


def benchmark(sizes=(500, 1000, 2000), count=20):
    """Có sẵn. Mỗi n một dòng (n, ms bản cũ, ms bản mới) cho cùng count ngân sách (một nửa không có combo); hạt giống 22."""
    rows = []
    for size in sizes:
        rng = random.Random(22)
        items = [("X%d" % k, "x", rng.randint(1, 5000) * 2) for k in range(size)]
        budgets = [rng.randint(1, 5000) * 4 + (k % 2) for k in range(count)]
        rows.append((size, timeit.timeit(lambda: slow_many(items, budgets), number=1) * 1000,
                     timeit.timeit(lambda: fast_many(items, budgets), number=1) * 1000))
    return rows
