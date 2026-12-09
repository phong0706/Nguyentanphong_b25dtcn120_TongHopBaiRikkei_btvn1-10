class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class Player:
    def __init__(self):
        self.head = None       # bài đầu danh sách phát
        self.tail = None       # bài cuối danh sách phát
        self.current = None    # bài đang phát, None khi chưa phát bài nào

    def add_last(self, code):
        # Cho sẵn, đã đúng: thêm bài vào cuối, nối đủ hai chiều
        node = Node(code)
        if self.tail is None:
            self.head = node
            self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node

    def play_first(self):
        # Danh sách rỗng thì báo lỗi, không đụng tới current
        if self.head is None:
            return "Danh sách phát đang trống."
        self.current = self.head
        return "Đang phát: " + self.current.value

    def next_song(self):
        # Chưa phát bài nào thì không có "bài tiếp theo" để tính
        if self.current is None:
            return "Chưa phát bài nào."
        # Đang ở bài cuối: giữ nguyên current
        if self.current.next is None:
            return "Đã ở bài cuối, không thể chuyển tiếp."
        self.current = self.current.next
        return "Đang phát: " + self.current.value

    def prev_song(self):
        # Chưa phát bài nào thì không có "bài trước" để tính
        if self.current is None:
            return "Chưa phát bài nào."
        # Đang ở bài đầu: giữ nguyên current
        if self.current.prev is None:
            return "Đã ở bài đầu, không thể lùi."
        self.current = self.current.prev
        return "Đang phát: " + self.current.value