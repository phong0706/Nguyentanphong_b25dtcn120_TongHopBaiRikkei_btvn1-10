"""Chương trình menu dòng lệnh lịch khám Bệnh viện Tâm Anh. Chạy: python main.py"""
from lich_kham import make_visits, check_doctor, visits_of, add_visit


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TÂM ANH - LỊCH KHÁM TRONG NGÀY =====")
    print("1. Xem lịch khám")
    print("2. Tra lượt khám của bác sĩ")
    print("3. Thêm lượt khám")
    print("4. Thoát")


def show_rows(rows, start):
    """Có sẵn. In từng dòng "2. BS104 | 08:30 | BN2002" với vị trí bắt đầu start."""
    for k, (doctor, time, patient) in enumerate(rows, start):
        print("%d. %s | %s | %s" % (k, doctor, time, patient))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
