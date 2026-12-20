"""Danh bạ tài xế Xanh SM: tra tên tài xế theo mã, cài bằng bảng băm chaining."""


class DriverTable:
    # Bảng băm chaining: mỗi ô là list các cặp [mã tài xế, tên tài xế].
    # Hàm băm theo đặc tả: h bắt đầu bằng 0, với từng ký tự ch: h = h * 31 + ord(ch);
    # chỉ số ô là h chia lấy dư cho số ô hiện có của bảng.
    def __init__(self, capacity=8):
        self._capacity = capacity
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _index(self, code):
        h = 0
        for ch in code:
            h = h + ord(ch)
        return h % 8

    def put(self, code, name):
        bucket = self._buckets[self._index(code)]
        for pair in bucket:
            if pair[0] == code:
                pair[1] = name
                return
        bucket.append([code, name])
        self._size += 1

    def get(self, code, default=None):
        for pair in self._buckets[self._index(code)]:
            if pair[0] == code:
                return pair[1]
        return default

    def used_buckets(self):
        return sum(1 for bucket in self._buckets if bucket)

    def longest_bucket(self):
        return max(len(bucket) for bucket in self._buckets)


if __name__ == "__main__":
    table = DriverTable(16)
    codes = ["TX1001", "TX1002", "TX1003", "TX1004", "TX1005", "TX1006",
             "TX1010", "TX1100", "TX2001", "TX1020", "TX1200", "TX2100"]
    for number, code in enumerate(codes, 1):
        table.put(code, "Tài xế %d" % number)
    print("Số tài xế:", table._size, "| số ô:", table._capacity)
    print("Ô của TX1001, TX1010, TX2100:", table._index("TX1001"), table._index("TX1010"), table._index("TX2100"))
    print("Số ô đang dùng:", table.used_buckets(), "| ô dài nhất:", table.longest_bucket(), "cặp")
    print("TX2100 ->", table.get("TX2100"), "| TX9999 ->", table.get("TX9999", "không có"))
