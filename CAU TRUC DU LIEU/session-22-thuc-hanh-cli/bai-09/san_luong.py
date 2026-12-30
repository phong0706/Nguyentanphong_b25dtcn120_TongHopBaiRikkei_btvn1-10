"""Báo cáo sản lượng theo ngày của nhà máy Vinamilk: bản cũ cộng lại từng ngày, bản mới dùng mảng cộng dồn."""
import random
import timeit


def make_output():
    """Có sẵn. Sản lượng mỗi ngày (nghìn hộp) của một dây chuyền, ngày 1 là phần tử đầu."""
    return [320, 340, 310, 0, 280, 360, 390, 370, 150, 330, 390, 340]


def slow_total(output, first, last):
    """Có sẵn. Bản cũ: tổng sản lượng từ ngày first đến ngày last (từ 1, gồm hai đầu), cộng từng ngày."""
    total = 0
    for day in range(first, last + 1):
        total += output[day - 1]
    return total


def slow_best(output, k):
    """Có sẵn. Bản cũ: (ngày bắt đầu, tổng) của k ngày liên tiếp có sản lượng cao nhất, bằng nhau chọn kỳ sớm nhất."""
    best = None
    for start in range(1, len(output) - k + 2):
        total = slow_total(output, start, start + k - 1)
        if best is None or total > best[1]:
            best = (start, total)
    return best


def slow_report(output, requests):
    """Có sẵn. Bản cũ: trả list kết quả cho các yêu cầu ("T", first, last) hoặc ("K", k)."""
    results = []
    for request in requests:
        if request[0] == "T":
            results.append(slow_total(output, request[1], request[2]))
        else:
            results.append(slow_best(output, request[1]))
    return results


def parse_requests(text, days):
    """text dạng "T 3 7; K 4": trả list yêu cầu ("T", first, last) với 1 <= first <= last <= days, hoặc ("K", k) với 1 <= k <= days. Rỗng thì báo lỗi; yêu cầu thứ m sai thì báo kèm số thứ tự và chuỗi đã nhập."""
    raise NotImplementedError


def build_prefix(output):
    """Mảng cộng dồn có số 0 ở đầu."""
    raise NotImplementedError


def fast_total(prefix, first, last):
    """Bản mới: cùng kết quả với slow_total, bằng một phép trừ."""
    raise NotImplementedError


def fast_best(prefix, k):
    """Bản mới: cùng kết quả với slow_best (kể cả quy tắc chọn kỳ sớm nhất), mỗi kỳ một phép trừ."""
    raise NotImplementedError


def fast_report(output, requests):
    """Bản mới: cùng kết quả với slow_report; mảng cộng dồn chỉ dựng MỘT lần cho cả loạt yêu cầu."""
    raise NotImplementedError


def benchmark(sizes=(2000, 4000, 8000), count=200):
    """Có sẵn. Mỗi n một dòng (n, ms bản cũ, ms bản mới) cho cùng count yêu cầu "T" ngẫu nhiên và 2 yêu cầu "K"; hạt giống 22."""
    rows = []
    for size in sizes:
        rng = random.Random(22)
        output = [rng.randint(0, 400) for _ in range(size)]
        requests = [("K", size // 4), ("K", size // 2)]
        for _ in range(count):
            a, b = rng.randint(1, size), rng.randint(1, size)
            requests.append(("T", min(a, b), max(a, b)))
        rows.append((size, timeit.timeit(lambda: slow_report(output, requests), number=1) * 1000,
                     timeit.timeit(lambda: fast_report(output, requests), number=1) * 1000))
    return rows
