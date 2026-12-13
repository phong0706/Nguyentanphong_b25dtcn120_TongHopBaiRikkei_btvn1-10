"""
Danh sách đặt cọc CellphoneS.

Danh sách là danh sách liên kết đơn:
- head: khách đứng đầu (vị trí 1).
- tail: khách đứng cuối (vị trí n).

Vị trí đếm từ 1. Các hàm nghiệp vụ không gọi input() hay print();
việc hiển thị do main.py đảm nhiệm.
"""

import re

# Mã khách hợp lệ: "KH" theo sau là một hoặc nhiều chữ số (đã đổi sang chữ hoa)
MAU_MA_KHACH = re.compile(r"^KH\d+$")


class Node:
    """Một khách đặt cọc."""

    def __init__(self, ma_khach, tiep=None):
        self.ma_khach = ma_khach   # mã khách, ví dụ "KH101"
        self.tiep = tiep           # khách đứng ngay sau; None nếu là khách cuối


def to_text(dau):
    """Chuyển chuỗi node bắt đầu từ dau thành chuỗi hiển thị, kết thúc bằng 'None'."""
    cac_phan = []
    hien_tai = dau
    while hien_tai is not None:
        cac_phan.append(hien_tai.ma_khach)
        hien_tai = hien_tai.tiep
    cac_phan.append("None")
    return " -> ".join(cac_phan)


def chuan_hoa_ma(thong_tin):
    """Đưa mã nhập vào về chữ hoa, bỏ khoảng trắng hai đầu. Trả về None nếu sai dạng."""
    ma = thong_tin.strip().upper()
    if MAU_MA_KHACH.match(ma):
        return ma
    return None


class PreorderList:
    """Danh sách đặt cọc, lưu bằng danh sách liên kết đơn có head và tail."""

    def __init__(self):
        self.head = None        # khách vị trí 1
        self.tail = None        # khách vị trí n
        self.so_khach = 0       # số khách hiện có

    def dem(self):
        """Trả về số khách trong danh sách."""
        return self.so_khach

    def _node_tai(self, vi):
        """Trả về node ở vị trí vi. Giả định 1 <= vi <= so_khach."""
        hien_tai = self.head
        for _ in range(vi - 1):
            hien_tai = hien_tai.tiep
        return hien_tai

    def get(self, vi):
        """Trả về node ở vị trí vi (đếm từ 1). Trả về None nếu vị trí ngoài danh sách."""
        if vi < 1 or vi > self.so_khach:
            return None
        return self._node_tai(vi)

    def tim_vi(self, ma_khach):
        """Trả về vị trí của ma_khach, đếm từ 1. Trả về 0 nếu không có."""
        stt = 1
        hien_tai = self.head
        while hien_tai is not None:
            if hien_tai.ma_khach == ma_khach:
                return stt
            stt += 1
            hien_tai = hien_tai.tiep
        return 0

    def them_cuoi(self, ma_khach):
        """Thêm khách vào cuối danh sách. Trả về vị trí của khách vừa thêm."""
        self.chen_tai(self.so_khach + 1, ma_khach)
        return self.so_khach

    def chen_tai(self, vi, ma_khach):
        """Chèn khách vào vị trí vi (1 đến n+1). Khách cũ từ vị trí vi trở đi lùi xuống 1 vị trí.
        Báo ValueError nếu vi ngoài khoảng cho phép."""
        n = self.so_khach
        if vi < 1 or vi > n + 1:
            raise ValueError("vị trí chèn không hợp lệ")

        node_moi = Node(ma_khach)
        if vi == 1:
            # Chèn đầu: đổi head. Nếu danh sách đang rỗng thì node mới cũng là tail
            node_moi.tiep = self.head
            self.head = node_moi
            if self.tail is None:
                self.tail = node_moi
        else:
            if vi == n + 1:
                truoc = self.tail                 # đã có tail, không cần đi từ đầu
            else:
                truoc = self._node_tai(vi - 1)    # node đứng trước vị trí vi
            node_moi.tiep = truoc.tiep
            truoc.tiep = node_moi
            if truoc is self.tail:
                # Chèn cuối: đổi tail
                self.tail = node_moi
        self.so_khach += 1

    def huy_tai(self, vi):
        """Hủy suất ở vị trí vi (1 đến n). Trả về mã khách đã hủy.
        Báo ValueError nếu vi ngoài khoảng cho phép (kể cả danh sách rỗng)."""
        n = self.so_khach
        if vi < 1 or vi > n:
            raise ValueError("vị trí hủy không hợp lệ")

        if vi == 1:
            # Hủy đầu: đổi head. Nếu hết khách thì tail cũng về None
            node = self.head
            self.head = node.tiep
            if self.head is None:
                self.tail = None
        else:
            truoc = self._node_tai(vi - 1)
            node = truoc.tiep
            truoc.tiep = node.tiep
            if node is self.tail:
                # Hủy cuối: lùi tail về node đứng trước
                self.tail = truoc
        node.tiep = None
        self.so_khach -= 1
        return node.ma_khach

    def page(self, vi_bat_dau, so_khach_trang=3):
        """Sinh các cặp (vị trí, mã khách) cho một trang bắt đầu từ vi_bat_dau.
        Trang tối đa so_khach_trang khách; trang cuối có thể ít hơn.
        Vị trí ngoài danh sách thì không sinh gì."""
        n = self.so_khach
        if vi_bat_dau < 1 or vi_bat_dau > n:
            return
        node = self._node_tai(vi_bat_dau)
        stt = vi_bat_dau
        da_in = 0
        while node is not None and da_in < so_khach_trang:
            yield (stt, node.ma_khach)
            node = node.tiep
            stt += 1
            da_in += 1


def make_list():
    """Tạo danh sách mẫu gồm KH101 đến KH105."""
    ds = PreorderList()
    for so in range(101, 106):
        ds.them_cuoi(f"KH{so}")
    return ds