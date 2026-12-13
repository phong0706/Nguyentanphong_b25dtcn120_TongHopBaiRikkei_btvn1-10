"""Hàng yêu cầu hỗ trợ của tổng đài Tiki, dùng collections.deque."""
from collections import deque


class SupportDesk:
    """Hàng yêu cầu: yêu cầu thường xếp cuối, yêu cầu gấp xếp đầu, luôn phục vụ người đứng đầu."""

    def __init__(self):
        # waiting: hàng chờ. Đầu trái là người được phục vụ tiếp, đầu phải là người đến sau cùng
        self.waiting = deque()
        # recent: 3 yêu cầu đã phục vụ gần nhất. Đầu trái là mới nhất.
        # Khi đã đủ 3, appendleft tự bỏ phần tử ở đầu phải (cũ nhất)
        self.recent = deque(maxlen=3)

    def add(self, code):
        # Yêu cầu thường: thêm vào cuối hàng (đầu phải)
        self.waiting.append(code)

    def add_urgent(self, code):
        # Yêu cầu gấp: thêm lên đầu hàng (đầu trái). Gấp đến sau thì đứng trước gấp đến trước
        self.waiting.appendleft(code)

    def serve(self):
        # Phục vụ người đứng đầu hàng (đầu trái). Hàng rỗng thì trả None, không ghi vào recent
        if not self.waiting:
            return None
        code = self.waiting.popleft()
        self.recent.appendleft(code)
        return code

    def recent_list(self):
        # Mã 3 yêu cầu được phục vụ gần nhất, mới nhất trước
        return list(self.recent)


if __name__ == "__main__":
    desk = SupportDesk()
    for code in ("YC01", "YC02", "YC03"):
        desk.add(code)
    desk.add_urgent("GAP1")
    print("Phục vụ:", [desk.serve() for _ in range(3)])
    desk.add("YC04")
    print("Phục vụ:", desk.serve(), desk.serve(), desk.serve())
    print("3 yêu cầu gần nhất:", desk.recent_list())