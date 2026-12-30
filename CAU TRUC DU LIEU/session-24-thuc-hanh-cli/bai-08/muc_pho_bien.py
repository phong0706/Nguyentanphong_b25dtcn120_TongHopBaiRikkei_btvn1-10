"""Tìm thời lượng xem phổ biến nhất của một tập phim trên VieON bằng hai giải pháp, kiểm chứng theo tính chất và đo thời gian."""
import random
import timeit


def make_minutes():
    """Có sẵn. Số phút đã xem của từng lượt xem một tập phim 45 phút."""
    return [45, 12, 45, 3, 12, 30, 12, 45, 3, 44]


def parse_number(text, low, high, name):
    """Có sẵn. Đọc số nguyên từ low đến high; sai thì báo "<name> phải là số nguyên từ <low> đến <high>"."""
    t = text.strip()
    if not t.isdigit() or not low <= int(t) <= high:
        raise ValueError("%s phải là số nguyên từ %d đến %d" % (name, low, high))
    return int(t)


def mode_draft(minutes):
    """Có sẵn. Bản nháp của đồng nghiệp, chưa kiểm chứng."""
    counts = {}
    for value in minutes:
        counts[value] = counts.get(value, 0) + 1
    best = None
    for value in counts:
        if best is None or counts[value] >= counts[best]:
            best = value
    return best


def mode_v1(minutes):
    """Giải pháp 1 (vét cạn): mức xuất hiện nhiều lần nhất, hòa thì lấy mức NHỎ nhất; với mỗi lượt xem, đếm lại số lần mức đó xuất hiện trong cả danh sách. Danh sách rỗng trả None."""
    raise NotImplementedError


def mode_v2(minutes):
    """Giải pháp 2: cùng kết quả với mode_v1, đếm bằng từ điển trong một lượt rồi chọn mức theo cùng quy tắc."""
    raise NotImplementedError


def choose(text):
    """Trả hàm ứng với giải pháp "1", "2" hoặc "3" (3 là bản nháp mode_draft)."""
    raise NotImplementedError


def violations(minutes, answer):
    """Các tính chất mà answer vi phạm, theo đúng thứ tự: "rỗng phải trả None" (danh sách rỗng mà answer khác None; khi đó không xét tiếp), "không có trong dữ liệu", "chưa phải nhiều nhất" (có mức xuất hiện nhiều hơn), "chưa phải nhỏ nhất trong các mức hòa". Đúng hết thì trả []."""
    raise NotImplementedError


def random_case(rng, max_size, max_value):
    """Sinh một bộ: gọi rng.randint(0, max_size) lấy số lượt xem, rồi với mỗi lượt gọi rng.randint(1, max_value)."""
    raise NotImplementedError


def property_check(func, seed, rounds, max_size=8, max_value=4):
    """Tạo random.Random(seed), sinh rounds bộ, gọi func trên bản sao của từng bộ và xét violations. Trả (số bộ vi phạm, bộ vi phạm đầu tiên hoặc None, list vi phạm của bộ đó hoặc [])."""
    raise NotImplementedError


def benchmark(sizes=(500, 1000, 2000)):
    """Có sẵn. Mỗi n một dòng (n, ms giải pháp 1, ms giải pháp 2) trên n lượt xem có 45 mức khác nhau."""
    rows = []
    for size in sizes:
        rng = random.Random(24)
        minutes = [rng.randint(1, 45) for _ in range(size)]
        rows.append((size, min(timeit.repeat(lambda: mode_v1(minutes), number=1, repeat=3)) * 1000,
                     min(timeit.repeat(lambda: mode_v2(minutes), number=1, repeat=3)) * 1000))
    return rows
