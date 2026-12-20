"""Sổ giao dịch QR theo lô của VNPAY: viết lại bản cũ chậm, giữ nguyên kết quả và lỗi."""
import random
import timeit


def check_tx(code, time_text, amount_text):
    """Có sẵn. Kiểm tra (mã QR + 4 chữ số, giờ HH:MM:SS, số tiền nguyên 1000 đến 500000000); trả (giờ, mã, tiền)."""
    c = code.strip().upper()
    if len(c) != 6 or c[:2] != "QR" or not c[2:].isdigit():
        raise ValueError("mã phải có dạng QR và 4 chữ số")
    t = time_text.strip()
    p = t.split(":")
    if len(t) != 8 or len(p) != 3 or not all(len(x) == 2 and x.isdigit() for x in p) \
            or int(p[0]) > 23 or int(p[1]) > 59 or int(p[2]) > 59:
        raise ValueError("giờ phải có dạng HH:MM:SS")
    a = amount_text.strip()
    if not a.isdigit() or not 1000 <= int(a) <= 500000000:
        raise ValueError("số tiền phải là số nguyên từ 1000 đến 500000000")
    return t, c, int(a)


def parse_batch(text, used):
    """Có sẵn. Đọc lô "mã giờ tiền; mã giờ tiền; ..." (bỏ phần rỗng); used là tập mã đã có trong sổ.

    Lỗi đầu tiên làm hỏng cả lô: "Giao dịch thứ <k>: <lỗi>"; lô rỗng: "Lô không có giao dịch nào". Trả list (giờ, mã, tiền) theo thứ tự trong lô.
    """
    rows, seen = [], set()
    parts = [p for p in text.split(";") if p.strip()]
    if not parts:
        raise ValueError("Lô không có giao dịch nào")
    for k, part in enumerate(parts, 1):
        fields = part.split()
        try:
            if len(fields) != 3:
                raise ValueError("phải gồm mã, giờ và số tiền")
            row = check_tx(*fields)
            if row[1] in used or row[1] in seen:
                raise ValueError("mã đã có: " + row[1])
        except ValueError as error:
            raise ValueError("Giao dịch thứ %d: %s" % (k, error))
        seen.add(row[1])
        rows.append(row)
    return rows


class SlowBook:
    """Có sẵn. Bản cũ: đúng nhưng chậm. Sổ luôn theo giờ tăng dần, cùng giờ thì mã nhỏ trước."""

    def __init__(self, rows=()):
        self.rows = list(rows)

    def add_batch(self, text):
        """Có sẵn. Thêm cả lô (hỏng một giao dịch thì không thêm gì); trả số giao dịch đã thêm."""
        batch = parse_batch(text, {row[1] for row in self.rows})
        self.rows.extend(batch)
        n = len(self.rows)
        for i in range(n - 1):  # Selection sort lại cả sổ sau MỖI lô
            m = i
            for j in range(i + 1, n):
                if (self.rows[j][0], self.rows[j][1]) < (self.rows[m][0], self.rows[m][1]):
                    m = j
            self.rows[i], self.rows[m] = self.rows[m], self.rows[i]
        return len(batch)

    def between(self, start, end):
        """Có sẵn. Các giao dịch có giờ từ start đến end (tính cả hai đầu), theo thứ tự sổ."""
        if start > end:
            raise ValueError("Giờ bắt đầu không được muộn hơn giờ kết thúc")
        return [row for row in self.rows if start <= row[0] <= end]

    def snapshot(self):
        """Có sẵn. Bản chép của sổ."""
        return list(self.rows)


class Book:
    """Bản mới: cùng giao diện, cùng kết quả, cùng thông báo lỗi với SlowBook; thêm một lô b giao dịch vào sổ n giao dịch tốn O(n + b log b)."""

    def __init__(self, rows=()):
        # Tự chọn cách lưu; rows là các giao dịch (giờ, mã, tiền) đã đúng thứ tự (không được tạo SlowBook bên trong).
        raise NotImplementedError

    def add_batch(self, text):
        """Thêm cả lô; trả số giao dịch đã thêm. Xếp riêng lô (Merge sort tự viết), rồi trộn lô với sổ."""
        raise NotImplementedError

    def between(self, start, end):
        """Các giao dịch có giờ từ start đến end (tính cả hai đầu), theo thứ tự sổ."""
        raise NotImplementedError

    def snapshot(self):
        """Bản chép của sổ."""
        raise NotImplementedError


def make_rows():
    """Có sẵn. Sổ mẫu đầu ca: 5 giao dịch đã đúng thứ tự."""
    return [("08:00:05", "QR1003", 150000), ("08:00:05", "QR1007", 89000), ("08:02:40", "QR1001", 1200000),
            ("08:05:00", "QR1002", 45000), ("08:09:30", "QR1005", 320000)]


def benchmark(sizes=(500, 1000, 2000)):
    """Mỗi n một dòng (n, ms bản cũ, ms bản mới): sổ n giao dịch, thêm 5 lô 100 giao dịch (hạt giống 9)."""
    raise NotImplementedError
