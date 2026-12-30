"""Chương trình menu dòng lệnh thu nhỏ bộ dữ liệu sai của Điện Máy Xanh. Chạy: python main.py"""
from thu_nho import make_log, peaks_brute, peaks_fast, parse_sales, is_failing, first_failing, shrink


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ĐIỆN MÁY XANH - THU NHỎ BỘ DỮ LIỆU SAI =====")
    print("1. Xem nhật ký")
    print("2. Tìm bộ sai đầu tiên")
    print("3. Thu nhỏ một bộ trong nhật ký")
    print("4. Thu nhỏ bộ tự nhập")
    print("5. Thoát")


def show_shrink(case):
    """Có sẵn. Thu nhỏ case rồi in kết quả."""
    small, tries = shrink(case, lambda c: is_failing(peaks_fast, peaks_brute, c))
    print("Bộ %s (%d ngày) thu nhỏ còn %s (%d ngày) sau %d lần thử" % (case, len(case), small, len(small), tries))
    print("Với bộ nhỏ nhất: bản đang chạy cho %d, bản đối chứng cho %d" % (peaks_fast(list(small)), peaks_brute(list(small))))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
