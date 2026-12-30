import random
from bisect import bisect_left


def count_brute(prices, low, high):
    # Có sẵn. Bản đối chứng: đếm số giá nằm trong khoảng [low, high].
    count = 0
    for price in prices:
        if low <= price <= high:
            count += 1
    return count


def count_fast(prices, low, high):
    # Có sẵn. Bản đang kiểm thử, còn lỗi ở đầu trên của khoảng: KHÔNG sửa hàm này.
    return bisect_left(prices, high) - bisect_left(prices, low)


def count_failures(cases):
    # Có sẵn. Số bộ làm count_fast khác count_brute.
    return sum(1 for prices, low, high in cases if count_fast(prices, low, high) != count_brute(prices, low, high))


def describe(cases):
    # Có sẵn. Thống kê bảng dữ liệu thử.
    empty = sum(1 for prices, low, high in cases if not prices)
    repeated = sum(1 for prices, low, high in cases if len(set(prices)) < len(prices))
    on_edge = sum(1 for prices, low, high in cases if high in prices)
    invalid = sum(1 for prices, low, high in cases if low > high or prices != sorted(prices))
    return f"{len(cases)} bộ: {empty} rỗng, {repeated} có giá trùng, {on_edge} có giá bằng high, {invalid} không hợp lệ"


def random_case(rng):
    # Một bộ (prices, low, high) sinh từ rng: 0 đến 8 giá đã xếp tăng dần, mọi số từ 0 đến 9, low <= high.
    size = random.randint(0, 8)
    prices = [rng.randint(0, 1000000) for _ in range(size)]
    low = rng.randint(0, 9)
    high = rng.randint(0, 9)
    return prices, low, high


def make_cases(seed, count):
    # count bộ dữ liệu sinh từ hạt giống seed; cùng seed thì cùng các bộ.
    rng = random.Random()
    return [random_case(rng) for _ in range(count)]


if __name__ == "__main__":
    print(make_cases(1, 3))
    cases = make_cases(1, 200)
    print(describe(cases))
    print("số bộ làm lộ lỗi:", count_failures(cases))
    print("chạy lại có ra đúng các bộ đó:", cases == make_cases(1, 200))
