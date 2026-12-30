"""Đối chiếu hai cách đếm cặp hóa đơn dùng hết phiếu quà tặng trên KiotViet."""
import random


def count_pairs_v1(amounts, target):
    """Có sẵn. Bản còn lỗi của một đồng nghiệp, dùng để thử công cụ đối chiếu."""
    seen = {}
    count = 0
    for amount in amounts:
        seen[amount] = seen.get(amount, 0) + 1
        count += seen.get(target - amount, 0)
    return count


def count_pairs_brute(amounts, target):
    """Vét cạn: số cặp vị trí (i, j), i < j, có amounts[i] + amounts[j] == target."""
    raise NotImplementedError


def count_pairs_fast(amounts, target):
    """Một lượt duyệt với từ điển đếm số lần đã gặp của từng giá trị; kết quả như vét cạn."""
    raise NotImplementedError


def random_case(rng):
    """Một bộ (amounts, target) từ rng, theo thứ tự: size từ 0 đến 7; size giá trị từ 0 đến 5; target từ 0 đến 10."""
    raise NotImplementedError


def make_cases(seed, count):
    """count bộ dữ liệu sinh từ random.Random(seed)."""
    raise NotImplementedError


def compare(fast, brute, cases):
    """(số thứ tự từ 1, bộ dữ liệu) của bộ đầu tiên làm hai hàm khác nhau; mỗi hàm nhận bản sao; không có thì None."""
    raise NotImplementedError


def summary(fast, brute, seed, count):
    """Dòng tổng kết một lần đối chiếu count bộ với hạt giống seed."""
    raise NotImplementedError


if __name__ == "__main__":
    print(count_pairs_brute([50, 30, 50, 20, 50], 100), count_pairs_fast([50, 30, 50, 20, 50], 100))
    print(count_pairs_brute([30, 70, 30, 70], 100), count_pairs_fast([30, 70, 30, 70], 100))
    print(make_cases(23, 2))
    print(summary(count_pairs_v1, count_pairs_brute, 23, 200))
    print(summary(count_pairs_fast, count_pairs_brute, 23, 200))
