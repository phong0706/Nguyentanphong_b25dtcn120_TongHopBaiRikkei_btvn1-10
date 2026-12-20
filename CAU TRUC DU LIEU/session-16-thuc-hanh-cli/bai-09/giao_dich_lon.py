"""Bảng giao dịch lớn trong ngày của MB Bank: viết lại bản cũ chậm, giữ nguyên kết quả và lỗi."""
import random
import timeit


def check_tx(code, amount_text, time_text):
    """Có sẵn. Kiểm tra (mã GD + 4 chữ số, số tiền nguyên 1000 đến 2000000000, giờ HH:MM:SS); trả (mã, số tiền, giờ)."""
    c = code.strip().upper()
    if len(c) != 6 or c[:2] != "GD" or not c[2:].isdigit():
        raise ValueError("Mã giao dịch phải có dạng GD và 4 chữ số")
    a = amount_text.strip()
    if not a.isdigit() or not 1000 <= int(a) <= 2000000000:
        raise ValueError("Số tiền phải là số nguyên từ 1000 đến 2000000000")
    t = time_text.strip()
    p = t.split(":")
    if len(t) != 8 or len(p) != 3 or not all(len(x) == 2 and x.isdigit() for x in p) \
            or int(p[0]) > 23 or int(p[1]) > 59 or int(p[2]) > 59:
        raise ValueError("Giờ phải có dạng HH:MM:SS")
    return c, int(a), t


class SlowLedger:
    """Có sẵn. Bản cũ: đúng nhưng chậm. Thứ tự: số tiền giảm dần, cùng tiền thì giờ sớm trước, rồi mã nhỏ trước."""

    def __init__(self):
        self.rows = []

    def add(self, code, amount_text, time_text):
        """Có sẵn. Thêm giao dịch; trả hạng (đếm từ 1)."""
        c, a, t = check_tx(code, amount_text, time_text)
        for row in self.rows:
            if row[0] == c:
                raise ValueError("Mã giao dịch đã có: " + c)
        self.rows.append((c, a, t))
        n = len(self.rows)
        for i in range(n - 1):  # Bubble sort không có cờ, chạy lại cả bảng sau MỖI lần thêm
            for j in range(n - 1 - i):
                x, y = self.rows[j], self.rows[j + 1]
                if (-x[1], x[2], x[0]) > (-y[1], y[2], y[0]):
                    self.rows[j], self.rows[j + 1] = y, x
        return self.rows.index((c, a, t)) + 1

    def top(self, k_text):
        """Có sẵn. k giao dịch lớn nhất (k từ 1 đến số giao dịch)."""
        k = k_text.strip()
        if not k.isdigit() or not 1 <= int(k) <= len(self.rows):
            raise ValueError("Số giao dịch phải từ 1 đến %d" % len(self.rows))
        return list(self.rows[:int(k)])

    def remove(self, code):
        """Có sẵn. Hủy giao dịch; trả số tiền."""
        c = code.strip().upper()
        for row in self.rows:
            if row[0] == c:
                self.rows.remove(row)
                return row[1]
        raise ValueError("Không có giao dịch " + c)


class Ledger:
    """Bản mới: cùng giao diện, cùng kết quả và cùng thông báo lỗi với SlowLedger, nhanh hơn nhiều."""

    def __init__(self):
        # Tự chọn cách lưu (không được tạo SlowLedger bên trong).
        raise NotImplementedError

    def add(self, code, amount_text, time_text):
        """Thêm giao dịch; trả hạng (đếm từ 1)."""
        raise NotImplementedError

    def top(self, k_text):
        """k giao dịch lớn nhất (k từ 1 đến số giao dịch)."""
        raise NotImplementedError

    def remove(self, code):
        """Hủy giao dịch; trả số tiền."""
        raise NotImplementedError


def make_ledger(kind=Ledger):
    """Có sẵn. Bảng mẫu 4 giao dịch."""
    ledger = kind()
    for row in (("GD0001", "150000000", "09:15:00"), ("GD0002", "980000000", "09:16:30"),
                ("GD0003", "150000000", "08:59:59"), ("GD0004", "42000000", "10:00:00")):
        ledger.add(*row)
    return ledger


def benchmark(sizes=(100, 200, 400)):
    """Mỗi n một dòng (n, ms bản cũ, ms bản mới): thêm n giao dịch ngẫu nhiên (hạt giống 9)."""
    raise NotImplementedError
