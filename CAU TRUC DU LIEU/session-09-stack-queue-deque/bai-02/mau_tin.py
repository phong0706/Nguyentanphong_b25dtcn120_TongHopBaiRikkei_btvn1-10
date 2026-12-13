"""Kiểm tra dấu ngoặc trong mẫu tin nhắn gửi khách hàng Tiki."""

# Ba cặp ngoặc hợp lệ: dấu mở -> dấu đóng tương ứng
CAC_CAP = {"(": ")", "[": "]", "{": "}"}
DAU_MO = "([{"
DAU_DONG = ")]}"


def matches(open_ch, close_ch):
    # True nếu dấu mở open_ch và dấu đóng close_ch là đúng một cặp: (), [] hoặc {}.
    # Phải kiểm tra cả cặp, không chỉ kiểm tra từng dấu có thuộc nhóm ngoặc hay không.
    return CAC_CAP.get(open_ch) == close_ch


def is_balanced(template):
    # True nếu mọi dấu ngoặc trong mẫu tin nhắn mở, đóng đúng cặp và đúng thứ tự lồng nhau.
    # Hàm không bao giờ ném lỗi, kể cả khi mẫu sai, để công cụ kiểm tra chạy hết cả lô.
    stack = []  # ngăn xếp các dấu mở chưa được đóng
    for ch in template:
        if ch in DAU_MO:
            # Dấu mở: đẩy vào ngăn xếp
            stack.append(ch)
        elif ch in DAU_DONG:
            if not stack:
                # Đóng thừa: không còn dấu mở nào để khớp
                return False
            top = stack.pop()  # dấu mở gần nhất
            if not matches(top, ch):
                # Lệch cặp: dấu đóng không khớp với dấu mở gần nhất
                return False
    # Mở thừa: hết chuỗi mà ngăn xếp vẫn còn dấu mở
    return not stack


if __name__ == "__main__":
    templates = [
        "Chào {ten}, đơn [{ma_don}] đã giao (dự kiến {ngay}).",
        "Mã {ma_giam] giảm 10%",
        "Đơn (dự kiến {ngay}",
        "Hoàn tiền) cho đơn {ma_don}",
        "Không có ngoặc",
    ]
    for t in templates:
        print("Hợp lệ" if is_balanced(t) else "Sai ngoặc", "|", t)