class DriverIndex:
    # Bảng băm chaining tự mở rộng (Lesson 03).
    # load_factor(): số cặp chia số ô (số thực, ví dụ 7 / 8 = 0.875).
    # put: sau khi THÊM khóa mới, nếu hệ số tải lớn hơn 0.75 thì gọi _resize().
    # _resize(): gấp đôi số ô, đặt lại MỌI cặp vào ô theo _index mới; số cặp không đổi.
    def __init__(self, capacity=8):
        self._capacity = capacity
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _index(self, code):
        h = 0
        for ch in code:
            h = h * 31 + ord(ch)
        return h % self._capacity

    def put(self, code, name):
        bucket = self._buckets[self._index(code)]
        for pair in bucket:
            if pair[0] == code:
                pair[1] = name
                return
        bucket.append([code, name])
        self._size += 1
        if self.load_factor() > 0.75:
            self._resize()

    def get(self, code, default=None):
        for pair in self._buckets[self._index(code)]:
            if pair[0] == code:
                return pair[1]
        return default

    def size(self):
        return self._size

    def load_factor(self):
        return self._size / self._capacity

    def _resize(self):
        old_buckets = self._buckets
        self._capacity *= 2
        self._buckets = [[] for _ in range(self._capacity)]
        for bucket in old_buckets:
            for pair in bucket:
                self._buckets[self._index(pair[0])].append(pair)


index = DriverIndex()
for number in range(1, 14):
    index.put("TX%04d" % (1000 + number), "Tài xế %d" % number)
    if number in (6, 7, 13):
        print("Sau %2d tài xế: %2d ô, size %2d, hệ số tải %s" % (number, index._capacity, index.size(), index.load_factor()))
found = sum(1 for number in range(1, 14) if index.get("TX%04d" % (1000 + number)) == "Tài xế %d" % number)
print("Tra đúng: %d/13" % found)