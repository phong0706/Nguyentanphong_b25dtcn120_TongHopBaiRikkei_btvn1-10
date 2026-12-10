"""Module cài đặt danh sách đặt cọc CellphoneS bằng danh sách liên kết đơn có head và tail."""


class Node:
    """Một nút trong danh sách liên kết đơn."""

    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class PreorderList:
    """Danh sách khách đặt cọc dùng danh sách liên kết đơn (chỉ số nội bộ đếm từ 0)."""

    def __init__(self):
        self.head = None
        self.tail = None

    def is_empty(self):
        """Kiểm tra danh sách có đang rỗng hay không."""
        return self.head is None

    def count(self):
        """Đếm tổng số khách hiện có trong danh sách."""
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def to_text(self):
        """Trả về chuỗi biểu diễn danh sách dạng 'KH101 -> KH102 -> None'."""
        result = ""
        current = self.head
        while current is not None:
            result += f"{current.value} -> "
            current = current.next
        result += "None"
        return result

    def contains(self, value):
        """Kiểm tra mã khách đã tồn tại trong danh sách hay chưa."""
        current = self.head
        while current is not None:
            if current.value == value:
                return True
            current = current.next
        return False

    def add_last(self, value):
        """Thêm một khách vào cuối danh sách (O(1))."""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def get(self, index):
        """Lấy mã khách tại chỉ số index (đếm từ 0). Ném IndexError nếu ngoài phạm vi."""
        total = self.count()
        if not isinstance(index, int) or index < 0 or index >= total:
            raise IndexError("Chỉ số ngoài phạm vi")

        current = self.head
        step = 0
        while step < index:
            current = current.next
            step += 1
        return current.value

    def insert_at(self, index, value):
        """Chèn khách vào chỉ số index (từ 0 đến n). Cập nhật đúng head và tail."""
        total = self.count()
        if not isinstance(index, int) or index < 0 or index > total:
            raise IndexError("Chỉ số ngoài phạm vi")

        new_node = Node(value)

        # Bẫy 2: Chèn vào đầu danh sách (index == 0) hoặc danh sách rỗng
        if index == 0:
            new_node.next = self.head
            self.head = new_node
            if self.tail is None:
                self.tail = new_node
            return

        # Bẫy 1: Chèn vào cuối danh sách (index == total) -> O(1) nhờ con trỏ tail
        if index == total:
            self.tail.next = new_node
            self.tail = new_node
            return

        # Chèn vào vị trí giữa (1 <= index < total)
        prev_node = self.head
        step = 0
        while step < index - 1:
            prev_node = prev_node.next
            step += 1

        new_node.next = prev_node.next
        prev_node.next = new_node

    def remove_at(self, index):
        """Xóa node tại chỉ số index (0 đến n - 1) và trả về giá trị bị xóa."""
        total = self.count()
        if not isinstance(index, int) or index < 0 or index >= total:
            raise IndexError("Chỉ số ngoài phạm vi")

        # Bẫy 2: Xóa ở đầu danh sách (index == 0)
        if index == 0:
            removed_value = self.head.value
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            return removed_value

        # Duyệt tới node đứng trước vị trí cần xóa (index - 1)
        prev_node = self.head
        step = 0
        while step < index - 1:
            prev_node = prev_node.next
            step += 1

        target_node = prev_node.next
        removed_value = target_node.value
        prev_node.next = target_node.next

        # Bẫy 1: Xóa ở cuối danh sách phải lùi tail về prev_node
        if target_node is self.tail:
            self.tail = prev_node

        return removed_value

    def page(self, start, page_size=3):
        """Trả về tuple các cặp (vị_trí, mã_khách) tối đa page_size khách từ vị trí start (đếm từ 1)."""
        total = self.count()
        if total == 0:
            raise ValueError("Danh sách đang trống")
        if not isinstance(start, int) or start < 1 or start > total:
            raise ValueError(f"Vị trí phải từ 1 đến {total}")

        current = self.head
        pos = 1
        while pos < start:
            current = current.next
            pos += 1

        result = ()
        taken = 0
        while current is not None and taken < page_size:
            result += ((pos, current.value),)
            current = current.next
            pos += 1
            taken += 1

        return result


def validate_code(raw_code):
    """Chuẩn hóa và kiểm tra mã khách dạng KH + 3 chữ số (VD: KH101)."""
    if not isinstance(raw_code, str):
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")

    normalized = raw_code.strip().upper()
    if len(normalized) != 5 or not normalized.startswith("KH") or not normalized[2:].isdigit():
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")

    return normalized


def make_list():
    """Khởi tạo danh sách đặt cọc mẫu gồm KH101 đến KH105."""
    preorder_list = PreorderList()
    for number in range(101, 106):
        preorder_list.add_last(f"KH{number}")
    return preorder_list


def deposit(preorder_list, raw_code):
    """Nhận đặt cọc mới (thêm cuối). Trả về (mã_khách, vị_trí)."""
    code = validate_code(raw_code)
    if preorder_list.contains(code):
        raise ValueError(f"Khách {code} đã có trong danh sách")

    preorder_list.add_last(code)
    return code, preorder_list.count()


def prioritize(preorder_list, raw_code, pos):
    """Chèn khách ưu tiên vào vị trí pos (đếm từ 1..n+1). Kiểm tra mã trước vị trí."""
    code = validate_code(raw_code)
    if preorder_list.contains(code):
        raise ValueError(f"Khách {code} đã có trong danh sách")

    total = preorder_list.count()
    if not isinstance(pos, int) or pos < 1 or pos > total + 1:
        raise ValueError(f"Vị trí phải từ 1 đến {total + 1}")

    preorder_list.insert_at(pos - 1, code)
    return code


def cancel_at(preorder_list, pos):
    """Hủy suất đặt cọc theo vị trí pos (đếm từ 1..n). Trả về mã khách đã hủy."""
    total = preorder_list.count()
    if total == 0:
        raise ValueError("Danh sách đang trống")
    if not isinstance(pos, int) or pos < 1 or pos > total:
        raise ValueError(f"Vị trí phải từ 1 đến {total}")

    return preorder_list.remove_at(pos - 1)


def page(preorder_list, start, page_size=3):
    """Lấy một trang tối đa page_size khách bắt đầu từ vị trí start (đếm từ 1)."""
    return preorder_list.page(start, page_size)