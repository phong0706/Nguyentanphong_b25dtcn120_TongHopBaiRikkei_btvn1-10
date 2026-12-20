"""Xếp chuỗi đơn chờ đóng gói (danh sách liên kết đơn) theo thời gian hẹn của kho Lazada."""


class Node:
    def __init__(self, code, minutes):
        self.code = code
        self.minutes = minutes
        self.next = None


class OrderChain:
    def __init__(self):
        # Có sẵn: đầu, cuối, số nút của danh sách liên kết đơn (Session 07).
        self.head = None
        self.tail = None
        self.size = 0

    def add(self, code, minutes):
        """Có sẵn. Thêm một đơn vào cuối chuỗi, O(1)."""
        node = Node(code, minutes)
        if self.head is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def lines(self):
        """Có sẵn. Các dòng "LZ101 (30 phút)" theo thứ tự chuỗi."""
        out, cur = [], self.head
        while cur is not None:
            out.append("%s (%d phút)" % (cur.code, cur.minutes))
            cur = cur.next
        return out

    def sort_by_time(self):
        """Xếp lại chuỗi theo phút tăng dần bằng cách nối lại các nút (không tạo nút mới, không dùng list); cùng phút giữ thứ tự cũ; trả về số phép so sánh."""
        raise NotImplementedError


if __name__ == "__main__":
    chain = OrderChain()
    for code, minutes in (("LZ101", 30), ("LZ102", 10), ("LZ103", 45), ("LZ104", 10), ("LZ105", 20)):
        chain.add(code, minutes)
    chain.sort_by_time()
    print(" -> ".join(chain.lines()))
    chain.add("LZ106", 5)
    print("Thêm LZ106 sau khi xếp:", chain.lines()[-1], "| số đơn:", chain.size)
    chain.sort_by_time()
    print("Xếp lại:", chain.lines()[0], "| cuối:", chain.tail.code)
    empty = OrderChain()
    print("Chuỗi rỗng:", empty.sort_by_time(), empty.lines(), empty.tail)
    done = OrderChain()
    for k in range(1, 6):
        done.add("LZ20%d" % k, 10 * k)
    print("Chuỗi 5 đơn đã xếp:", done.sort_by_time(), "phép so sánh")
