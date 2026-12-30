"""Gán đơn cho bưu cục gần nhất dọc quốc lộ (GHN): vị trí chèn rồi so hai bưu cục hai bên."""
from bisect import bisect_left, bisect_right


def nearest(posts, km):
    """(tên, khoảng cách km) của bưu cục gần km nhất; cách đều thì chọn bưu cục km nhỏ hơn; list rỗng trả None."""
    raise NotImplementedError


def within(posts, km, radius):
    """List tên bưu cục trong đoạn [km - radius, km + radius], theo km tăng dần; bán kính âm trả thông báo."""
    raise NotImplementedError


def assign(posts, orders):
    """Dòng gán cho từng đơn (mã, km): "<mã> -> <bưu cục> (<d> km)"; dữ liệu sai in lý do."""
    raise NotImplementedError


if __name__ == "__main__":
    posts = [(12.0, "Thủ Đức"), (27.5, "Dĩ An"), (31.5, "Biên Hòa"), (60.0, "Trảng Bom"), (95.0, "Dầu Giây")]
    orders = [("GH301", 5.0), ("GH302", 29.5), ("GH303", 31.5), ("GH304", 70.0), ("GH305", 140.0), ("GH306", -3.0)]
    for line in assign(posts, orders):
        print(line)
    print(within(posts, 30.0, 4.0))
    print(within(posts, 30.0, 1.5))
    print(within(posts, 30.0, -1))
    print(assign([], [("GH307", 10.0)]))
