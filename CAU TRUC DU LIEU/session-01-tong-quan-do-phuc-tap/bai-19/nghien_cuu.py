"""So sánh duplicate_codes (sắp xếp bản sao) và collections.Counter với 200.000 đơn."""

from collections import Counter
import timeit

from cskh import duplicate_codes as duplicate_codes_sorted_copy


def duplicate_codes_counter(orders):
    """Dùng Counter để đếm tần suất và sorted để giữ thứ tự tăng dần."""
    counts = Counter(order["code"] for order in orders)
    return sorted(code for code, freq in counts.items() if freq >= 2)


def build_orders(n=200_000):
    statuses = ("Đang giao", "Đã giao", "Chờ lấy hàng", "Đã hủy")
    data = []
    for i in range(n):
        code_id = i if i % 20 != 0 else (i // 20) % 5000
        data.append({
            "code": f"DH{code_id:07d}",
            "buyer": f"khach.{i % 2000}",
            "status": statuses[i % len(statuses)],
        })
    return data


def main():
    orders = build_orders(200_000)

    out_sort = duplicate_codes_sorted_copy(orders)
    out_counter = duplicate_codes_counter(orders)
    assert out_sort == out_counter, "Hai cách trả về kết quả khác nhau"

    runs = 5
    avg_sort = timeit.timeit(lambda: duplicate_codes_sorted_copy(orders), number=runs) / runs
    avg_counter = timeit.timeit(lambda: duplicate_codes_counter(orders), number=runs) / runs

    print(f"Tổng số đơn: {len(orders)} | Số mã trùng: {len(out_sort)}")
    print(f"{'Phương pháp':<30} | {'Trung bình (s)':<16} | {'Thứ tự tăng dần'}")
    print("-" * 72)
    print(f"{'Sắp xếp bản sao (cskh.py)':<30} | {avg_sort:<16.6f} | {'Có'}")
    print(f"{'Counter + sorted(...)':<30} | {avg_counter:<16.6f} | {'Có (nhờ sorted)'}")


if __name__ == "__main__":
    main()