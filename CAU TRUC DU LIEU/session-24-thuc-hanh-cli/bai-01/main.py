"""Chương trình menu dòng lệnh chạy bảng test điểm thưởng Co.opmart. Chạy: python main.py"""
from bang_test import make_cases, money, points_v1, points_v2, add_case, run_table, summary


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CO.OPMART - BẢNG TEST ĐIỂM THƯỞNG =====")
    print("1. Xem bảng test")
    print("2. Thêm dòng test")
    print("3. Chạy bảng với bản đang chạy")
    print("4. Chạy bảng với bản mới")
    print("5. Thoát")


def show_run(name, func, cases):
    """Có sẵn. Chạy bảng test với func, in từng dòng và dòng tổng kết."""
    results = run_table(func, cases)
    for k, (amount, expected, actual, ok) in enumerate(results, 1):
        print("%d. %s | mong đợi %d | thực tế %s | %s" % (k, money(amount), expected, actual, "ĐẠT" if ok else "SAI"))
    passed, total, first = summary(results)
    if first is None:
        print("%s: %d/%d dòng đạt" % (name, passed, total))
    else:
        print("%s: %d/%d dòng đạt, dòng sai đầu tiên: %s" % (name, passed, total, money(first)))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
