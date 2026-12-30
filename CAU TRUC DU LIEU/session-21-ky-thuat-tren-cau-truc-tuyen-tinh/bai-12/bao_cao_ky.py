"""Báo cáo doanh thu theo tuần và so sánh với kỳ liền trước cho chủ khách sạn trên iVIVU: mảng cộng dồn."""


def build_prefix(revenue):
    """Mảng cộng dồn dài len(revenue) + 1: prefix[0] = 0, prefix[k] = tổng doanh thu k ngày đầu."""
    raise NotImplementedError


def period_total(prefix, first_day, last_day):
    """Tổng từ ngày first_day đến hết ngày last_day (ngày đếm từ 1); khoảng sai báo ValueError("khoảng ngày không hợp lệ")."""
    raise NotImplementedError


def week_totals(prefix):
    """List tổng doanh thu từng tuần 7 ngày kể từ ngày 1; tuần cuối có thể ít hơn 7 ngày."""
    raise NotImplementedError


def growth(prefix, first_day, last_day):
    """Trả (tổng kỳ này, tổng kỳ liền trước cùng số ngày, chênh lệch); kỳ trước không nằm trọn trong sổ thì trả (tổng kỳ này, None, None)."""
    raise NotImplementedError


def period_line(prefix, first_day, last_day):
    """Dòng báo cáo của một kỳ; khoảng sai thì ghi "khoảng ngày không hợp lệ" thay vì dừng chương trình."""
    raise NotImplementedError


def report(revenue, periods):
    """Dòng đầu là tổng từng tuần, sau đó mỗi kỳ một dòng; mảng cộng dồn chỉ dựng một lần."""
    raise NotImplementedError


if __name__ == "__main__":
    revenue = [42, 38, 51, 60, 75, 80, 47, 39, 55, 63, 70, 88, 91, 52, 44, 58]
    for line in report(revenue, [(8, 14), (4, 6), (15, 16), (3, 5), (1, 16), (5, 3), (10, 17), (0, 4)]):
        print(line)
    print(report([], [(1, 1)]))
