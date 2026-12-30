"""Theo dõi điện tiêu thụ theo ngày của khách hàng EVN: mảng cộng dồn cho câu hỏi theo khoảng, cửa sổ trượt cho k ngày liên tiếp."""


def make_usage():
    """Có sẵn. Số kWh tiêu thụ mỗi ngày trong 20 ngày của một hộ (ngày 1 là phần tử đầu)."""
    return [8, 7, 9, 12, 15, 14, 9, 8, 8, 11, 18, 21, 19, 10, 9, 7, 8, 16, 20, 17]


def check_int(text, low, high, name):
    """Có sẵn. Số nguyên từ low đến high; sai thì báo "<name> phải là số nguyên từ <low> đến <high>"."""
    t = text.strip()
    if not t.isdigit() or not low <= int(t) <= high:
        raise ValueError("%s phải là số nguyên từ %d đến %d" % (name, low, high))
    return int(t)


def build_prefix(usage):
    """Mảng cộng dồn có số 0 ở đầu."""
    raise NotImplementedError


def usage_between(prefix, first, last):
    """Tổng kWh từ ngày first đến ngày last (từ 1, gồm cả hai đầu) bằng một phép trừ. first > last thì báo lỗi."""
    raise NotImplementedError


def compare_previous(prefix, first, last):
    """So kỳ [first, last] với kỳ LIỀN TRƯỚC có cùng số ngày: trả (kWh kỳ này, kWh kỳ trước, chênh lệch); kỳ trước không đủ ngày thì trả (kWh kỳ này, None, None)."""
    raise NotImplementedError


def peak_period(prefix, k):
    """k ngày liên tiếp dùng nhiều điện nhất: trả (ngày bắt đầu từ 1, tổng kWh); bằng nhau chọn kỳ SỚM nhất; k không hợp lệ trả None. Mỗi kỳ tính bằng một phép trừ trên prefix."""
    raise NotImplementedError


def periods_over(prefix, k, limit):
    """Ngày bắt đầu (từ 1) của mọi kỳ k ngày liên tiếp có tổng kWh LỚN HƠN limit, tăng dần. k không hợp lệ trả list rỗng."""
    raise NotImplementedError
