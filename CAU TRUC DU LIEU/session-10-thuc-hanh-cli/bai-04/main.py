"""Chương trình menu ứng dụng đọc báo VnExpress."""
from doc_bao import Reader, visit, go_back, go_forward, history

MENU = """===== VNEXPRESS - ĐỌC BÁO =====
1. Xem bài đang đọc
2. Mở bài
3. Quay lại
4. Tiến tới
5. Xem lịch sử
6. Thoát"""

HISTORY_MENU = """1. Danh sách quay lại
2. Danh sách tiến tới"""


def show_history(r):
    """Menu phụ: in danh sách quay lại hoặc tiến tới, bài tới trước đứng trước."""
    print(HISTORY_MENU)
    choice = input("Chọn (1-2): ").strip()
    if choice == "1":
        kind = "back"
    elif choice == "2":
        kind = "forward"
    else:
        print("Lựa chọn không hợp lệ.")
        return
    codes = history(r, kind)
    print(", ".join(codes) if codes else "(trống)")


def main():
    r = Reader()
    while True:
        print(MENU)
        choice = input("Chọn chức năng (1-6): ").strip()
        if choice == "1":
            print(f"Đang đọc: {r.current}")
        elif choice == "2":
            code = input("Mã bài: ")
            try:
                print(f"Đang đọc: {visit(r, code)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                print(f"Đang đọc: {go_back(r)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            try:
                print(f"Đang đọc: {go_forward(r)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            show_history(r)
        elif choice == "6":
            print("Cảm ơn bạn đã đọc VnExpress!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()