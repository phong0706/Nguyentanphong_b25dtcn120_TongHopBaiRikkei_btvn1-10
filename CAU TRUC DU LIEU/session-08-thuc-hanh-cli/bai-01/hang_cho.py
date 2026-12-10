"""Module cài đặt hàng chờ Viettel Post bằng danh sách liên kết đơn có head và tail."""


class Node:
    """Một nút trong danh sách liên kết đơn."""

    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class WaitingLine:
    """Hàng chờ nhận hàng dùng danh sách liên kết đơn (head ở đầu, tail ở cuối)."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.issued = 0

    def is_empty(self):
        """Kiểm tra hàng chờ có đang rỗng hay không."""
        return self.head is None

    def count(self):
        """Đếm số lượng khách hiện có trong hàng chờ."""
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def to_text(self):
        """Trả về chuỗi biểu diễn hàng chờ dạng 'VP001 -> VP002 -> None'."""
        result = ""
        current = self.head
        while current is not None:
            result += f"{current.value} -> "
            current = current.next
        result += "None"
        return result

    def add_last(self, value):
        """Thêm một phần tử vào cuối hàng chờ (O(1))."""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def remove_first(self):
        """Lấy và xóa phần tử đầu hàng (O(1)). Ném IndexError nếu danh sách rỗng."""
        if self.head is None:
            raise IndexError("danh sách rỗng, không có phần tử để lấy")

        removed_value = self.head.value
        self.head = self.head.next

        # Bẫy 2: Lấy node cuối cùng phải đưa cả head và tail về None
        if self.head is None:
            self.tail = None

        return removed_value

    def find(self, value):
        """Tìm vị trí của phần tử trong hàng (đếm từ 1). Trả về None nếu không tìm thấy."""
        current = self.head
        pos = 1
        while current is not None:
            if current.value == value:
                return pos
            current = current.next
            pos += 1
        return None

    def remove(self, value):
        """Xóa node đầu tiên có giá trị bằng value. Trả về True nếu xóa được, False nếu không."""
        if self.head is None:
            return False

        # Trường hợp xóa đúng head
        if self.head.value == value:
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            return True

        # Trường hợp xóa ở giữa hoặc đúng tail
        prev_node = self.head
        current = self.head.next

        while current is not None:
            if current.value == value:
                prev_node.next = current.next
                # Bẫy 1: Xóa node tail phải lùi tail về prev_node
                if current is self.tail:
                    self.tail = prev_node
                return True
            prev_node = current
            current = current.next

        return False


def validate_ticket(raw_ticket):
    """Chuẩn hóa và kiểm tra số thứ tự dạng VP + 3 chữ số. Sai thì báo ValueError."""
    if not isinstance(raw_ticket, str):
        raise ValueError("Số thứ tự phải có dạng VP và 3 chữ số")

    normalized = raw_ticket.strip().upper()
    if len(normalized) != 5 or not normalized.startswith("VP") or not normalized[2:].isdigit():
        raise ValueError("Số thứ tự phải có dạng VP và 3 chữ số")

    return normalized


def take_ticket(line):
    """Cấp số thứ tự mới (VP001, VP002, ...), thêm vào cuối hàng và trả về mã số."""
    line.issued += 1
    ticket = f"VP{line.issued:03d}"
    line.add_last(ticket)
    return ticket


def make_line():
    """Khởi tạo hàng chờ mẫu đã cấp sẵn VP001 đến VP004."""
    line = WaitingLine()
    for _ in range(4):
        take_ticket(line)
    return line


def call_next(line):
    """Gọi khách tiếp theo ở đầu hàng. Trả về mã số hoặc None nếu hàng trống."""
    try:
        return line.remove_first()
    except IndexError:
        return None


def position(line, ticket):
    """Tra vị trí của khách trong hàng (đếm từ 1). Trả về None nếu không tìm thấy."""
    target = validate_ticket(ticket)
    return line.find(target)


def leave(line, ticket):
    """Xóa khách bỏ về khỏi hàng chờ. Trả về True nếu xóa thành công, False nếu không có."""
    target = validate_ticket(ticket)
    return line.remove(target)