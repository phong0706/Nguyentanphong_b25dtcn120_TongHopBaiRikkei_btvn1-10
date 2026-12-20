"""Tra cước chuyến đi Xanh SM theo mã chuyến cho bộ phận chăm sóc khách hàng."""


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn, ví dụ 125000 thành "125.000"."""
    return f"{amount:,}".replace(",", ".")


class TripLedger:
    # Bảng băm chaining: mỗi ô là list các cặp [mã chuyến, cước (số nguyên, đồng)].
    # get(code, default=None): duyệt các cặp trong ô của mã chuyến; không có thì trả default.
    # Chuyến dùng mã miễn phí có cước 0 đồng: vẫn là một chuyến có thật.
    def __init__(self, capacity=8):
        self._capacity = capacity
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _index(self, code):
        h = 0
        for ch in code:
            h = h * 31 + ord(ch)
        return h % self._capacity

    def put(self, code, fare):
        bucket = self._buckets[self._index(code)]
        for pair in bucket:
            if pair[0] == code:
                pair[1] = fare
                return
        bucket.append([code, fare])
        self._size += 1

    def get(self, code, default=None):
        bucket = self._buckets[self._index(code)]
        if bucket and bucket[0][0] == code:
            return bucket[0][1]
        return None


def fare_message(ledger, code):
    fare = ledger.get(code)
    if fare:
        return "Chuyến " + code + ": " + money(fare) + "đ"
    return "Không tìm thấy chuyến " + code


if __name__ == "__main__":
    ledger = TripLedger()
    for code, fare in [("CX0001", 125000), ("CX0002", 48000), ("CX0009", 0), ("CX0017", 230000), ("CX0028", 61000)]:
        ledger.put(code, fare)
    for code in ("CX0001", "CX0009", "CX0017", "CX0028", "CX0099"):
        print(fare_message(ledger, code))
    print("Cước CX0099 (mặc định -1):", ledger.get("CX0099", -1))
