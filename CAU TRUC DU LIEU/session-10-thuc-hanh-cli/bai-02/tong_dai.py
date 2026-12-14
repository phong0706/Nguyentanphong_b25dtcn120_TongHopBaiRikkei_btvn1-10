"""Hàm nghiệp vụ cho tổng đài Mobifone: hàng đợi liên kết và xử lý cuộc gọi."""


class Node:
    """Một nút của hàng đợi liên kết."""

    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedQueue:
    """Hàng đợi FIFO bằng danh sách liên kết, giữ con trỏ head và tail."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0
        self.issued = 0  # số mã cuộc gọi CGxxx đã cấp, không giảm khi nhận cuộc gọi

    def enqueue(self, value):
        node = Node(value)
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")
        node = self.head
        self.head = node.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return node.value

    def peek(self):
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def is_empty(self):
        return self.head is None

    def size(self):
        return self._size


def _dang_cho(q, number):
    """Kiểm tra số điện thoại có đang nằm trong hàng chờ không (duyệt từ head đến hết)."""
    node = q.head
    while node is not None:
        if node.value[1] == number:
            return True
        node = node.next
    return False


def make_queue():
    """Tạo hàng chờ mẫu gồm 3 cuộc gọi."""
    q = LinkedQueue()
    q.enqueue(("CG001", "0901234567"))
    q.enqueue(("CG002", "0912000111"))
    q.enqueue(("CG003", "0388765432"))
    q.issued = 3
    return q


def incoming(q, number):
    """Xếp một cuộc gọi đến vào cuối hàng chờ; trả về (mã, số). Báo ValueError nếu số sai hoặc đang chờ."""
    number = number.strip()
    if len(number) != 10 or not number.startswith("0") or any(c not in "0123456789" for c in number):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    if _dang_cho(q, number):
        raise ValueError(f"Số {number} đang trong hàng chờ")
    q.issued += 1
    call = (f"CG{q.issued:03d}", number)
    q.enqueue(call)
    return call


def answer(q):
    """Nhận cuộc gọi đầu hàng và lấy ra khỏi hàng chờ; trả về (mã, số)."""
    if q.is_empty():
        raise ValueError("Không có cuộc gọi đang chờ")
    return q.dequeue()