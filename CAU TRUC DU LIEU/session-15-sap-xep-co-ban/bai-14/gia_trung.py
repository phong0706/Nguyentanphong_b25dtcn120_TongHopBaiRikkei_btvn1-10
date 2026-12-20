"""Phát hiện giá bị nhập trùng trong một lô hàng của người bán trên Lazada."""


def duplicated_prices_v1(prices):
    """Giải pháp 1: list tăng dần các giá xuất hiện từ 2 lần, mỗi giá một lần; không sửa prices."""
    raise NotImplementedError


def duplicated_prices_v2(prices):
    """Giải pháp 2: list tăng dần các giá xuất hiện từ 2 lần, mỗi giá một lần; không sửa prices."""
    raise NotImplementedError


def report(prices):
    """Dòng báo cáo cho người bán, dùng giải pháp đã chọn."""
    raise NotImplementedError


if __name__ == "__main__":
    batch = [149, 99, 259, 99, 389, 149, 75, 99, 459]
    print(report(batch), "|", duplicated_prices_v1(batch), duplicated_prices_v2(batch))
    print(report([120, 80, 95]))
    print(report([]))
    print("Lô gốc:", batch)
