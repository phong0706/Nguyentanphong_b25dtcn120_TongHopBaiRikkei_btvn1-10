"""
Hàng chờ nhận hàng Viettel Post.

Hàng chờ là danh sách liên kết đơn:
- head: khách đứng đầu, là người được gọi tiếp theo.
- tail: khách đứng cuối, là chỗ cấp số mới.

Các hàm nghiệp vụ không gọi input() hay print(). Việc hiển thị do main.py đảm nhiệm.
"""

import re

# Mã số hợp lệ: "VP" theo sau là một hoặc nhiều chữ số (đã đổi sang chữ hoa)
MAU_MA_SO = re.compile(r"^VP\d+$")


class Node:
    """Một khách trong hàng chờ."""

    def __init__(self, ma_so, tiep=None):
        self.ma_so = ma_so   # mã số thứ tự, ví dụ "VP001"
        self.tiep = tiep     # node khách đứng ngay sau; None nếu là khách cuối


def to_text(dau):
    """Chuyển chuỗi node bắt đầu từ dau thành chuỗi hiển thị, kết thúc bằng 'None'."""
    cac_phan = []
    hien_tai = dau
    while hien_tai is not None:
        cac_phan.append(hien_tai.ma_so)
        hien_tai = hien_tai.tiep
    cac_phan.append("None")
    return " -> ".join(cac_phan)


def chuan_hoa_ma(thong_tin):
    """Đưa mã nhập vào về chữ hoa, bỏ khoảng trắng hai đầu. Trả về None nếu sai dạng."""
    ma = thong_tin.strip().upper()
    if MAU_MA_SO.match(ma):
        return ma
    return None


class WaitingLine:
    """Hàng chờ nhận hàng, lưu bằng danh sách liên kết đơn."""

    def __init__(self):
        self.head = None      # khách được gọi tiếp
        self.tail = None      # khách cuối hàng
        self.so_luot = 0      # tổng số lượt đã cấp, chỉ tăng, không bao giờ giảm
        self.so_khach = 0     # số khách đang chờ

    def lay_so(self):
        """Cấp số mới ở cuối hàng. Trả về mã số, ví dụ 'VP005'."""
        self.so_luot += 1
        ma_so = f"VP{self.so_luot:03d}"
        node_moi = Node(ma_so)
        if self.tail is None:
            # Hàng đang trống: khách mới vừa là head vừa là tail
            self.head = node_moi
        else:
            self.tail.tiep = node_moi
        self.tail = node_moi
        self.so_khach += 1
        return ma_so

    def remove_first(self):
        """Gọi khách ở head và trả về mã số. Hàng rỗng thì báo IndexError."""
        if self.head is None:
            raise IndexError("danh sách rỗng, không có phần tử để lấy")
        node = self.head
        self.head = node.tiep
        if self.head is None:
            # Vừa gọi hết khách: tail cũng phải về None
            self.tail = None
        node.tiep = None
        self.so_khach -= 1
        return node.ma_so

    def remove(self, ma_so):
        """Bỏ khách có mã ma_so khỏi hàng (khách bỏ về). Trả về True nếu bỏ được, False nếu không có."""
        truoc = None
        hien_tai = self.head
        while hien_tai is not None:
            if hien_tai.ma_so == ma_so:
                if truoc is None:
                    # Trúng head
                    self.head = hien_tai.tiep
                else:
                    # Nối khách trước với khách sau
                    truoc.tiep = hien_tai.tiep
                if hien_tai is self.tail:
                    # Trúng tail: lùi tail về khách trước (None nếu hàng hết)
                    self.tail = truoc
                hien_tai.tiep = None
                self.so_khach -= 1
                return True
            truoc = hien_tai
            hien_tai = hien_tai.tiep
        return False

    def vi_tri(self, ma_so):
        """Trả về vị trí của ma_so, đếm từ 1. Trả về 0 nếu không có trong hàng."""
        stt = 1
        hien_tai = self.head
        while hien_tai is not None:
            if hien_tai.ma_so == ma_so:
                return stt
            stt += 1
            hien_tai = hien_tai.tiep
        return 0

    def dem(self):
        """Trả về số khách đang chờ."""
        return self.so_khach


def make_line():
    """Tạo hàng chờ mẫu đã cấp VP001 đến VP004."""
    line = WaitingLine()
    for _ in range(4):
        line.lay_so()
    return line