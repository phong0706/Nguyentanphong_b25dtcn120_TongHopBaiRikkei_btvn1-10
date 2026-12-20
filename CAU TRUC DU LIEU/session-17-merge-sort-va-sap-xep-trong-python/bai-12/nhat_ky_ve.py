"""Hợp nhất nhật ký giao dịch vé từ hai máy chủ FUTA."""


def merge_logs(log_a, log_b):
    """Trộn hai nhật ký đã xếp theo thời điểm; cùng thời điểm thì bản ghi máy chủ A trước; bỏ bản ghi trùng mã giao dịch. Trả (list mới, số bản bỏ)."""
    raise NotImplementedError


def valid_tickets(log):
    """Duyệt nhật ký đã hợp nhất; trả (list mã vé còn hiệu lực theo thứ tự bán, list cảnh báo)."""
    raise NotImplementedError


def report(log_a, log_b):
    """Các dòng báo cáo cuối ngày."""
    raise NotImplementedError


if __name__ == "__main__":
    log_a = [("07:00:05", "G01", "bán", "V101"), ("07:00:09", "G02", "bán", "V102"),
             ("07:02:00", "G04", "hủy", "V101"), ("07:05:30", "G06", "hủy", "V109")]
    log_b = [("07:00:05", "G01", "bán", "V101"), ("07:00:09", "G03", "bán", "V103"),
             ("07:02:00", "G04", "hủy", "V101"), ("07:03:10", "G05", "bán", "V102"), ("07:07:00", "G07", "đổi", "V103")]
    merged, dropped = merge_logs(log_a, log_b)
    print("Thứ tự:", ", ".join(r[1] for r in merged), "| bỏ", dropped)
    print("\n".join(report(log_a, log_b)))
    print(report([], []))
