"""Đếm số cách ghép hai sản phẩm dùng hết mã giảm giá của sàn Sendo: hai giải pháp cùng kết quả."""
import random
import timeit


def make_prices():
    """Có sẵn. Giá (nghìn đồng) của các sản phẩm trong một gian hàng, theo thứ tự đăng bán; nhiều sản phẩm cùng giá."""
    return [120, 80, 200, 120, 150, 50, 80, 120, 170, 100]


def check_voucher(text):
    """Có sẵn. Giá trị mã giảm giá (nghìn đồng) là số nguyên từ 1 đến 100000; trả int."""
    t = text.strip()
    if not t.isdigit() or not 1 <= int(t) <= 100000:
        raise ValueError("Mã giảm giá phải là số nguyên từ 1 đến 100000")
    return int(t)


def count_pairs_v1(prices, voucher):
    """Giải pháp 1: thử mọi cặp vị trí i < j, đếm số cặp có tổng đúng bằng voucher."""
    raise NotImplementedError


def count_pairs_v2(prices, voucher):
    """Giải pháp 2: duyệt một lượt, từ điển ghi số lần mỗi giá đã xuất hiện; kết quả phải bằng giải pháp 1."""
    raise NotImplementedError


def choose(which):
    """Trả hàm đếm theo lựa chọn "1" hoặc "2" (cho phép khoảng trắng); khác thì báo lỗi."""
    raise NotImplementedError


def count_many(count, prices, text):
    """text dạng "200; 240": trả list (voucher, số cách ghép) theo thứ tự nhập, dùng hàm count được truyền vào. Rỗng thì báo lỗi; mã thứ k sai thì báo kèm số thứ tự."""
    raise NotImplementedError


def benchmark(sizes=(500, 1000, 2000)):
    """Có sẵn. Mỗi n một dòng (n, ms giải pháp 1, ms giải pháp 2): n giá ngẫu nhiên từ 1 đến 300, voucher 300; hạt giống 22."""
    rows = []
    for size in sizes:
        rng = random.Random(22)
        prices = [rng.randint(1, 300) for _ in range(size)]
        rows.append((size, timeit.timeit(lambda: count_pairs_v1(prices, 300), number=1) * 1000,
                     timeit.timeit(lambda: count_pairs_v2(prices, 300), number=1) * 1000))
    return rows
