"""Đếm số cách ghép hai dịch vụ dùng hết voucher trên iVIVU khi nhiều dịch vụ cùng giá: bảng băm đếm số lần xuất hiện."""


def count_pairs_brute(prices, voucher):
    """Vét cạn để đối chiếu: số cặp vị trí (i, j) với i < j và prices[i] + prices[j] == voucher."""
    raise NotImplementedError


def count_pairs(prices, voucher):
    """Số cặp vị trí (i, j), i < j, có tổng bằng voucher; duyệt một lượt, từ điển đếm số lần mỗi giá đã xuất hiện."""
    raise NotImplementedError


def distinct_combos(prices, voucher):
    """Các tổ hợp GIÁ khác nhau (a, b) với a <= b, a + b == voucher, xếp tăng dần theo a; (a, a) chỉ hợp lệ khi giá a xuất hiện ít nhất hai lần."""
    raise NotImplementedError


def combo_report(prices, voucher):
    """Dòng báo cáo: "Voucher 600: 6 cách ghép, 3 tổ hợp giá: 150 + 450, 200 + 400, 300 + 300" hoặc "Voucher 999: không có cách ghép"."""
    raise NotImplementedError


if __name__ == "__main__":
    prices = [300, 150, 450, 300, 200, 400, 300, 150]
    for voucher in [600, 450, 900, 999, 300]:
        print(combo_report(prices, voucher))
    print(count_pairs_brute(prices, 600), count_pairs([250, 250, 250, 250], 500), distinct_combos([250, 250, 250, 250], 500))
    print(count_pairs([300], 600), distinct_combos([300], 600), count_pairs([], 600), distinct_combos([], 600))
