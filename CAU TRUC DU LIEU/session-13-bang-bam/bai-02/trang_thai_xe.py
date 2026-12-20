"""Bảng trạng thái xe điện của Xanh SM cho màn hình điều phối."""


class VehicleBoard:
    # Bảng băm chaining: mỗi ô là list các cặp [mã xe, trạng thái].
    # put(code, status): xe đã có thì cập nhật trạng thái (không tăng số xe), chưa có thì thêm cặp mới.
    # get(code, default=None): trạng thái hiện tại của xe; không có thì trả default.
    def __init__(self, capacity=8):
        self._capacity = capacity
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _index(self, code):
        h = 0
        for ch in code:
            h = h * 31 + ord(ch)
        return h % self._capacity

    def put(self, code, status):
        bucket = self._buckets[self._index(code)]
        for pair in bucket:
            if pair[0] == code:
                pair = [code, status]
        bucket.append((code, status))
        self._size += 1

    def get(self, code, default=None):
        for pair in self._buckets[self._index(code)]:
            if pair[0] == code:
                return pair[1]
        return default

    def size(self):
        return self._size

    def count_status(self, status):
        total = 0
        for bucket in self._buckets:
            for pair in bucket:
                if pair[1] == status:
                    total += 1
        return total


if __name__ == "__main__":
    board = VehicleBoard()
    board.put("XE1001", "Sẵn sàng")
    board.put("XE1009", "Sẵn sàng")
    board.put("XE1002", "Đang sạc")
    board.put("XE1001", "Đang chở khách")
    board.put("XE1001", "Sẵn sàng")
    board.put("XE1009", "Đang chở khách")
    print("XE1001:", board.get("XE1001"), "| XE1009:", board.get("XE1009"))
    print("Số xe:", board.size(), "| sẵn sàng:", board.count_status("Sẵn sàng"),
          "| đang chở khách:", board.count_status("Đang chở khách"))
    print("Ô của XE1001:", board._buckets[board._index("XE1001")])
