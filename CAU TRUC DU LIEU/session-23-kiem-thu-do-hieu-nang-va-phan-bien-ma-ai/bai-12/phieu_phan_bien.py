"""Phiếu phản biện tự động cho hàm "k mặt hàng bán chạy nhất" do trợ lý AI viết trên KiotViet."""
import random


def best_brute(sales, k):
    """Có sẵn. Bản đối chứng: k số lượng bán cao nhất, từ cao xuống thấp; k lớn hơn số mặt hàng thì trả tất cả."""
    return sorted(sales, reverse=True)[:k]


def ai_best_a(sales, k):
    """Có sẵn. Mã do trợ lý AI viết, bản A."""
    sales.sort(reverse=True)
    return sales[:k]


def ai_best_b(sales, k):
    """Có sẵn. Mã do trợ lý AI viết, bản B."""
    rest = list(sales)
    result = []
    for _ in range(k):
        best = max(rest)
        result.append(best)
        rest.remove(best)
    return result


def ai_best_c(sales, k):
    """Có sẵn. Mã do trợ lý AI viết, bản C."""
    return sorted(sales)[-k:]


def ai_best_d(sales, k):
    """Có sẵn. Mã do trợ lý AI viết, bản D."""
    return sorted(sales, reverse=True)[:k]


def make_cases(seed, count):
    """Có sẵn. count bộ (sales, k): 0 đến 6 số từ 0 đến 9; k từ 0 đến số mặt hàng cộng 1."""
    rng = random.Random(seed)
    cases = []
    for _ in range(count):
        sales = [rng.randint(0, 9) for _ in range(rng.randint(0, 6))]
        cases.append((sales, rng.randint(0, len(sales) + 1)))
    return cases


TABLE = [(([], 0), []), (([7], 1), [7]), (([5, 5, 5], 2), [5, 5]), (([3, 9, 4], 2), [9, 4]), (([3, 9], 5), [9, 3]), (([3, 9], 0), [])]



def table_step(func, table):
    """Bước 2: list số thứ tự (từ 1) các dòng ((sales, k), expected) không đạt; hàm báo lỗi cũng là không đạt."""
    raise NotImplementedError


def compare_step(func, brute, cases):
    """Bước 3: số bộ (sales, k) làm func khác brute; func báo lỗi cũng tính là khác; mỗi hàm nhận bản sao."""
    raise NotImplementedError


def side_effect_step(func, table):
    """List số thứ tự (từ 1) các dòng mà danh sách truyền vào bị đổi sau lời gọi; hàm báo lỗi vẫn được xét."""
    raise NotImplementedError


def decide(failed_rows, wrong, total, changed_rows):
    """Quyết định: "giữ" nếu cả ba bước đều sạch; "loại bỏ" nếu sai hơn nửa số bộ đối chiếu; còn lại "sửa"."""
    raise NotImplementedError


def review(name, func, brute, table, cases):
    """Năm dòng của phiếu phản biện một hàm."""
    raise NotImplementedError


if __name__ == "__main__":
    cases = make_cases(23, 200)
    for name, func in [("ai_best_a", ai_best_a), ("ai_best_b", ai_best_b), ("ai_best_c", ai_best_c), ("ai_best_d", ai_best_d)]:
        for line in review(name, func, best_brute, TABLE, cases):
            print(line)
