"""Ghép vé khứ hồi Bamboo Airways trong ngân sách: hai giải pháp cùng kết quả, đổi giải pháp, đo so sánh."""
from bisect import bisect_left, bisect_right
import random
import timeit


def make_flights():
    """Có sẵn. Dữ liệu mẫu: chiều đi Hà Nội - TP.HCM và chiều về, mỗi chuyến là (mã chuyến, giá vé); chưa xếp."""
    outs = [("QH201", 1290000), ("QH203", 1590000), ("QH205", 990000), ("QH207", 2190000), ("QH209", 1590000)]
    rets = [("QH202", 1390000), ("QH204", 890000), ("QH206", 1790000), ("QH208", 1390000), ("QH210", 2490000)]
    return outs, rets


def money(value):
    """Có sẵn. 2980000 -> "2.980.000đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def check_budget(text):
    """Có sẵn. Ngân sách là số nguyên từ 1 đến 100000000, cho phép dấu chấm ngăn cách; trả int."""
    t = text.strip().replace(".", "")
    if not t.isdigit() or not 1 <= int(t) <= 100000000:
        raise ValueError("Ngân sách phải là số nguyên từ 1 đến 100000000")
    return int(t)


def better(candidate, best):
    """Có sẵn. Cặp (mã đi, mã về, tổng) candidate tốt hơn best không: tổng lớn hơn; cùng tổng thì mã đi nhỏ hơn, rồi mã về nhỏ hơn."""
    if best is None:
        return True
    return (-candidate[2], candidate[0], candidate[1]) < (-best[2], best[0], best[1])


def best_pair_v1(outs, rets, budget):
    """Giải pháp 1: thử mọi cặp (chuyến đi, chuyến về); trả (mã đi, mã về, tổng) tốt nhất có tổng <= budget, hoặc None."""
    raise NotImplementedError


def best_pair_v2(outs, rets, budget):
    """Giải pháp 2: cùng kết quả với giải pháp 1; xếp một bản sao chiều về theo (giá, mã) rồi tìm nhị phân cho từng chuyến đi.

    Không sửa outs, rets; không thử mọi cặp.
    """
    raise NotImplementedError


def choose(which):
    """Trả hàm của giải pháp which ("1" hoặc "2")."""
    raise NotImplementedError


def many_budgets(find, outs, rets, text):
    """Đọc "3000000; 1.880.000" (bỏ phần rỗng); trả list (ngân sách, kết quả). Sai một ngân sách thì báo "Ngân sách thứ <k>: <lỗi>"."""
    raise NotImplementedError


def fake_flights(rng, count, prefix):
    """Có sẵn. count chuyến giả, giá từ 500.000 đến 5.000.000, bước 10.000."""
    return [(prefix + "%05d" % k, rng.randrange(500000, 5000001, 10000)) for k in range(count)]


def benchmark(sizes=(300, 600, 1200)):
    """Mỗi n một dòng (n, ms giải pháp 1, ms giải pháp 2): n chuyến mỗi chiều, ngân sách 4.000.000; hạt giống 20."""
    raise NotImplementedError
