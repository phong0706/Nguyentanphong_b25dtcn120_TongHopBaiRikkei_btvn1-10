"""Chọn tải trọng xe nhỏ nhất để chở hết kiện theo thứ tự tuyến trong số chuyến cho phép (GHN)."""


def trips_needed(weights, capacity):
    """Số chuyến khi xếp kiện lần lượt, đầy thì sang chuyến mới; mọi kiện phải không nặng hơn capacity."""
    raise NotImplementedError


def min_capacity(weights, max_trips):
    """(tải trọng nhỏ nhất chở hết trong tối đa max_trips chuyến, số lần gọi trips_needed); dữ liệu sai trả thông báo."""
    raise NotImplementedError


def plan(weights, capacity):
    """List các chuyến (mỗi chuyến là list khối lượng) khi xếp lần lượt với tải trọng capacity."""
    raise NotImplementedError


if __name__ == "__main__":
    weights = [12, 7, 30, 8, 15, 22, 5, 9]
    for max_trips in [3, 1, 8, 10]:
        print(max_trips, "chuyến ->", min_capacity(weights, max_trips))
    capacity, _ = min_capacity(weights, 3)
    print("Kế hoạch:", plan(weights, capacity))
    print(min_capacity([], 3), "|", min_capacity(weights, 0), "|", min_capacity([5, 0, 7], 2))
