"""Bảng số xe theo khu vực của Xanh SM: bảng băm tự mở rộng do AI đề xuất."""


class ZoneTable:
    # Bảng băm chaining tự mở rộng: khóa là mã khu vực, giá trị là số xe đang ở khu vực.
    # Hệ số tải vượt 0,75 thì gấp đôi số ô và băm lại.
    def __init__(self, capacity=8):
        self._capacity = capacity
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _index(self, key):
        h = 0
        for ch in key:
            h = h * 31 + ord(ch)
        return h % self._capacity

    def put(self, key, value):
        bucket = self._buckets[self._index(key)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
        else:
            bucket.append([key, value])
        self._size += 1
        if self._size / self._capacity > 0.75:
            self._resize()

    def get(self, key, default=None):
        for pair in self._buckets[self._index(key)]:
            if pair[0] == key:
                return pair[1]
        return None

    def size(self):
        return self._size

    def _resize(self):
        old_buckets = self._buckets
        self._buckets = [[] for _ in range(self._capacity * 2)]
        for bucket in old_buckets:
            for pair in bucket:
                self._buckets[self._index(pair[0])].append(pair)
        self._capacity *= 2


if __name__ == "__main__":
    zones = ZoneTable()
    for code, cars in [("HN-BD", 12), ("HN-CG", 8), ("HN-HK", 15)]:
        zones.put(code, cars)
    print("Ba Đình:", zones.get("HN-BD"), "| Cầu Giấy:", zones.get("HN-CG"), "| số khu vực:", zones.size())
