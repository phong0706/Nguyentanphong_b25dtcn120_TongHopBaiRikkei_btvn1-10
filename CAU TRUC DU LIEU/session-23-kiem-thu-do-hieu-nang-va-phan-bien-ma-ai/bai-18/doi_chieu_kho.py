"""Đối chiếu hai lớp quản lý tồn kho bằng chuỗi thao tác ngẫu nhiên trên KiotViet."""
import random


class StockBrute:
    """Có sẵn. Bản đối chứng: lưu tồn kho bằng list các cặp [mã, số tồn]."""

    def __init__(self):
        self.rows = []

    def add(self, code, quantity):
        for row in self.rows:
            if row[0] == code:
                row[1] += quantity
                return None
        self.rows.append([code, quantity])
        return None

    def remove(self, code, quantity):
        for row in self.rows:
            if row[0] == code and row[1] >= quantity:
                row[1] -= quantity
                return True
        return False

    def quantity(self, code):
        for row in self.rows:
            if row[0] == code:
                return row[1]
        return 0

    def codes(self):
        return sorted(row[0] for row in self.rows if row[1] > 0)


class StockV1:
    """Có sẵn. Bản dùng từ điển của một đồng nghiệp, còn lỗi."""

    def __init__(self):
        self.items = {}

    def add(self, code, quantity):
        self.items[code] = self.items.get(code, 0) + quantity
        return None

    def remove(self, code, quantity):
        if self.items.get(code, 0) > quantity:
            self.items[code] -= quantity
            return True
        return False

    def quantity(self, code):
        return self.items.get(code, 0)

    def codes(self):
        return sorted(self.items)


class StockFast:
    def __init__(self):
        self.items = {}

    def add(self, code, quantity):
        """Nhập thêm quantity món của mã code; trả None."""
        raise NotImplementedError

    def remove(self, code, quantity):
        """Xuất quantity món: đủ hàng thì trừ và trả True; không đủ thì giữ nguyên và trả False."""
        raise NotImplementedError

    def quantity(self, code):
        """Số tồn của mã code; mã chưa từng nhập thì 0."""
        raise NotImplementedError

    def codes(self):
        """List mã đang còn hàng (tồn lớn hơn 0), xếp tăng dần."""
        raise NotImplementedError


def random_ops(rng, count):
    """count thao tác từ rng; mỗi thao tác sinh theo thứ tự: loại (choice trong add, remove, quantity, codes); mã SP1..SP3 (trừ codes); số lượng 1..4 (chỉ add, remove)."""
    raise NotImplementedError


def run_ops(stock, ops):
    """Thực hiện lần lượt các thao tác trên stock; trả list kết quả của từng thao tác."""
    raise NotImplementedError


def first_diff(make_fast, make_brute, ops):
    """Số thứ tự (từ 1) của thao tác đầu tiên mà hai kho MỚI TẠO cho kết quả khác nhau; không có thì None."""
    raise NotImplementedError


def shrink_ops(ops, make_fast, make_brute):
    """Bỏ thử từng thao tác từ trái sang; chuỗi ngắn hơn vẫn làm hai kho khác nhau thì giữ và xét lại từ đầu."""
    raise NotImplementedError


def audit(name, make_fast, make_brute, seed, rounds, count):
    """Đối chiếu rounds chuỗi, mỗi chuỗi count thao tác, sinh nối tiếp từ random.Random(seed); trả dòng kết quả."""
    raise NotImplementedError


if __name__ == "__main__":
    ops = [("add", "SP1", 3), ("remove", "SP1", 5), ("remove", "SP1", 3), ("quantity", "SP1"), ("codes",)]
    print(run_ops(StockBrute(), ops))
    print(run_ops(StockV1(), ops))
    print(first_diff(StockV1, StockBrute, ops))
    print(random_ops(random.Random(23), 4))
    print(audit("StockV1", StockV1, StockBrute, 23, 100, 12))
    print(audit("StockFast", StockFast, StockBrute, 23, 100, 12))
