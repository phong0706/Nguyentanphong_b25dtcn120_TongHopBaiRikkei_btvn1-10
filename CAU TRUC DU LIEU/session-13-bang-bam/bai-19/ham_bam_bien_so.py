"""Đánh giá hàm băm cho sổ xe theo biển số của bãi xe Xanh SM."""


def hash_sum(key):
    """Có sẵn. Cộng mã ký tự."""
    h = 0
    for ch in key:
        h = h + ord(ch)
    return h


def hash_31(key):
    """Có sẵn. Hàm băm của bài học: h = h * 31 + ord(ch)."""
    h = 0
    for ch in key:
        h = h * 31 + ord(ch)
    return h


def hash_prefix(key):
    """Có sẵn. Chỉ dùng 3 ký tự đầu (mã tỉnh và sê-ri)."""
    return hash_31(key[:3])


class ChainedTable:
    def __init__(self, capacity, hash_func):
        # Kiểm tra capacity; lưu hàm băm được truyền vào; tạo các ô.
        raise NotImplementedError

    def put(self, key, value):
        """Thêm hoặc cập nhật; khóa được chuẩn hóa (bỏ khoảng trắng hai đầu, chữ in hoa)."""
        raise NotImplementedError

    def get(self, key, default=None):
        """Giá trị của khóa (đã chuẩn hóa), không có thì default."""
        raise NotImplementedError

    def stats(self):
        """Tuple (số cặp, số ô đang dùng, ô dài nhất, số phép so sánh trung bình khi tra một khóa có trong bảng)."""
        raise NotImplementedError


def compare_lines(keys, capacity):
    """Mỗi hàm băm có sẵn một dòng thống kê khi đưa mọi khóa vào bảng capacity ô."""
    raise NotImplementedError


if __name__ == "__main__":
    plates = ["29A%05d" % (i * 37 % 100000) for i in range(3000)] + ["30A%05d" % i for i in range(1000)] + [" 29a00037 "]
    for line in compare_lines(plates, 4096):
        print(line)
    table = ChainedTable(8, hash_31)
    table.put("51F12345", "XE1001")
    print(table.get(" 51f12345"), table.get("51F99999", "không có"), table.stats())
