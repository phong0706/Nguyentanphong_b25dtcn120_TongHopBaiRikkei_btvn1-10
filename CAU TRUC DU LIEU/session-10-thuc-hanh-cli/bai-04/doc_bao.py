"""Hàm nghiệp vụ cho ứng dụng đọc báo VnExpress: lịch sử quay lại và tiến tới."""
from collections import deque

HOME = "A100"


class Reader:
    """Trạng thái đọc báo: bài đang đọc, danh sách quay lại (tối đa 5 bài) và danh sách tiến tới."""

    def __init__(self):
        self.current = HOME
        self.back = deque(maxlen=5)  # khi đã đủ 5 bài, append tự bỏ bài cũ nhất bên trái
        self.forward = []  # ngăn xếp: phần tử cuối là bài sẽ tới trước


def check_code(code):
    """Chuẩn hóa mã bài về dạng A + 3 chữ số, viết hoa; sai dạng thì báo lỗi."""
    code = code.strip().upper()
    if len(code) != 4 or code[0] != "A" or any(c not in "0123456789" for c in code[1:]):
        raise ValueError("Mã bài phải có dạng A và 3 chữ số")
    return code


def visit(r, code):
    """Mở bài mới: bài đang đọc chuyển vào back, forward bị xóa sạch."""
    code = check_code(code)
    if code == r.current:
        raise ValueError(f"Bạn đang đọc bài {code}")
    r.back.append(r.current)
    r.current = code
    r.forward.clear()
    return code


def go_back(r):
    """Quay lại bài gần nhất; bài đang đọc chuyển vào forward."""
    if not r.back:
        raise ValueError("Không có bài để quay lại")
    r.forward.append(r.current)
    r.current = r.back.pop()
    return r.current


def go_forward(r):
    """Tiến tới bài vừa rời đi; bài đang đọc chuyển vào back."""
    if not r.forward:
        raise ValueError("Không có bài để tiến tới")
    r.back.append(r.current)
    r.current = r.forward.pop()
    return r.current


def history(r, kind):
    """Trả về danh sách bài theo thứ tự sẽ tới trước đứng trước, không làm đổi dữ liệu."""
    if kind == "back":
        return list(reversed(r.back))
    if kind == "forward":
        return list(reversed(r.forward))
    raise ValueError("Loại lịch sử không hợp lệ")