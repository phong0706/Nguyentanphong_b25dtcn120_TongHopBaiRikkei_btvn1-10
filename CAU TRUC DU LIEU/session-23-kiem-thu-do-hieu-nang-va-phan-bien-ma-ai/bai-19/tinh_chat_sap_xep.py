"""Kiểm thử theo tính chất cho hàm xếp đơn hàng theo giá trị trên KiotViet."""
import random

PROPERTIES = ["đã xếp", "đủ phần tử", "ổn định", "không sửa đầu vào"]


def sort_ok(orders):
    """Có sẵn. Xếp chèn trên bản sao: tăng dần theo giá trị, ổn định. orders là list (giá trị, mã đơn)."""
    result = []
    for order in orders:
        k = len(result)
        while k > 0 and result[k - 1][0] > order[0]:
            k -= 1
        result.insert(k, order)
    return result


def sort_v1(orders):
    """Có sẵn. Bản lỗi 1."""
    by_value = {}
    for order in orders:
        by_value[order[0]] = order
    return [by_value[value] for value in sorted(by_value)]


def sort_v2(orders):
    """Có sẵn. Bản lỗi 2."""
    result = list(orders)
    for i in range(len(result)):
        m = i
        for j in range(i + 1, len(result)):
            if result[j][0] <= result[m][0]:
                m = j
        result[i], result[m] = result[m], result[i]
    return result


def sort_v3(orders):
    """Có sẵn. Bản lỗi 3."""
    result = list(orders)
    for i in range(len(result) - 2):
        for j in range(len(result) - 2 - i):
            if result[j][0] > result[j + 1][0]:
                result[j], result[j + 1] = result[j + 1], result[j]
    return result


def sort_v4(orders):
    """Có sẵn. Bản lỗi 4."""
    orders.sort(key=lambda order: order[0])
    return orders


def is_sorted(orders):
    """True nếu giá trị của các đơn không giảm từ trái sang phải."""
    raise NotImplementedError


def same_items(before, after):
    """True nếu hai list có cùng các đơn với cùng số lần xuất hiện; không dùng hàm sắp xếp."""
    raise NotImplementedError


def is_stable(before, after):
    """True nếu với mỗi giá trị, các đơn có giá trị đó nằm trong after theo đúng thứ tự như trong before."""
    raise NotImplementedError


def check_sort(sort_func, orders):
    """List tên các tính chất bị vi phạm, theo thứ tự của PROPERTIES; hàm báo lỗi thì trả ["báo lỗi <tên loại lỗi>"]."""
    raise NotImplementedError


def random_orders(rng):
    """Một list đơn từ rng: số đơn từ 0 đến 6; đơn thứ k (đếm từ 1) là (giá trị từ 1 đến 3, "D" + str(k))."""
    raise NotImplementedError


def audit(name, sort_func, seed, count):
    """Chạy check_sort trên count bộ sinh từ random.Random(seed); trả dòng tổng kết số bộ vi phạm của từng tính chất."""
    raise NotImplementedError


if __name__ == "__main__":
    day = [(250, "D1"), (120, "D2"), (250, "D3"), (90, "D4"), (120, "D5")]
    print(sort_ok(day))
    for name, func in [("sort_ok", sort_ok), ("sort_v1", sort_v1), ("sort_v2", sort_v2), ("sort_v3", sort_v3), ("sort_v4", sort_v4)]:
        print(name, check_sort(func, day))
    for name, func in [("sort_ok", sort_ok), ("sort_v2", sort_v2), ("sort_v4", sort_v4)]:
        print(audit(name, func, 23, 200))
