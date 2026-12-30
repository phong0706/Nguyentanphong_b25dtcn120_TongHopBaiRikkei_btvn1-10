"""Chọn kỹ thuật tìm hai giá có tổng bằng voucher cho từng khách sạn trên iVIVU: vét cạn, hai con trỏ, xếp rồi hai con trỏ, bảng băm."""


def find_brute(prices, voucher):
    """Vét cạn: trả (i, j) đầu tiên với i < j và tổng bằng voucher, hoặc None."""
    raise NotImplementedError


def find_two_pointers(sorted_prices, voucher):
    """Hai con trỏ trên list ĐÃ xếp tăng dần: trả (lo, hi) với lo < hi, hoặc None."""
    raise NotImplementedError


def find_sorted_copy(prices, voucher):
    """List chưa xếp: xếp một bản sao gồm các bộ (giá, vị trí gốc), dùng hai con trỏ, trả hai VỊ TRÍ GỐC theo thứ tự tăng dần, hoặc None."""
    raise NotImplementedError


def find_hash(prices, voucher):
    """Duyệt một lượt với từ điển trên list chưa xếp: trả (i, j) với i < j, hoặc None."""
    raise NotImplementedError


def choose(size, already_sorted, memory_tight):
    """Tên kỹ thuật theo bảng quyết định của nhóm: "vét cạn", "hai con trỏ", "xếp rồi hai con trỏ" hoặc "bảng băm"."""
    raise NotImplementedError


def solve(prices, voucher, already_sorted=False, memory_tight=False):
    """Chọn kỹ thuật bằng choose rồi chạy đúng hàm tương ứng; trả (tên kỹ thuật, kết quả)."""
    raise NotImplementedError


if __name__ == "__main__":
    small = [150, 320, 480, 250, 600, 410]
    print(solve(small, 730), solve(small, 960))
    big = [50 + 7 * k for k in range(40)]
    print(solve(big, 408, already_sorted=True), solve(big, 407, already_sorted=True))
    mixed = [50 + 7 * ((k * 17) % 40) for k in range(40)]
    print(solve(mixed, 408), solve(mixed, 408, memory_tight=True))
    print(mixed[0], mixed[1], find_sorted_copy([600, 150, 480, 150], 300))
