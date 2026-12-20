"""Bảng xếp hạng tài xế FUTA nhận điểm theo lô: xếp lô nhỏ rồi trộn vào bảng đã xếp."""


def before(a, b):
    """Có sẵn. True nếu cặp (mã, điểm) a đứng trước b: điểm cao trước, cùng điểm mã nhỏ trước."""
    return a[1] > b[1] or (a[1] == b[1] and a[0] < b[0])


class DriverBoard:
    def __init__(self):
        # Tự chọn các thuộc tính lưu bảng xếp hạng (không xếp lại cả bảng sau mỗi lô).
        pass

    def apply_batch(self, updates):
        """Nhận list (mã, điểm) của một lô; trả list dòng: dòng tóm tắt rồi các dòng "Bỏ qua ..."."""
        raise NotImplementedError

    def top(self, k):
        """List k dòng đầu bảng dạng "1. TX117 4.95"; k <= 0 trả về []."""
        raise NotImplementedError

    def rank_of(self, code):
        """Thông báo "TX117 đứng thứ 1/5" hoặc "Không có tài xế TX999"."""
        raise NotImplementedError


if __name__ == "__main__":
    board = DriverBoard()
    print(board.apply_batch([("TX204", 4.8), ("TX117", 4.9), ("TX309", 4.8), ("TX221", 4.6)]))
    print(board.apply_batch([("TX221", 4.95), ("TX150", 4.8), ("TX309", 5.2), ("TX117", 4.7), ("TX150", 4.85)]))
    print("\n".join(board.top(3)))
    print(board.rank_of("TX117"), "|", board.rank_of("TX999"), "|", board.top(0))
