class CongViec:
    def __init__(self, ma_cv: str, ten_cv: str, ngay_thuc_hien: str, trang_thai: str):
        self.ma_cv = ma_cv
        self.ten_cv = ten_cv
        self.ngay_thuc_hien = ngay_thuc_hien
        self.trang_thai = trang_thai

    def __str__(self) -> str:
        return (
            f"Mã CV: {self.ma_cv} | "
            f"Tên CV: {self.ten_cv} | "
            f"Ngày thực hiện: {self.ngay_thuc_hien} | "
            f"Trạng thái: {self.trang_thai}"
        )


class Stack:
    def __init__(self):
        self._items = []

    def is_empty(self) -> bool:
        return len(self._items) == 0

    def push(self, item):
        """Thêm mới phần tử vào đỉnh stack."""
        self._items.append(item)

    def pop(self):
        """Lấy và loại bỏ phần tử ở đỉnh stack."""
        if self.is_empty():
            return None
        return self._items.pop()

    def peek(self):
        """Lấy và không loại bỏ phần tử ở đỉnh stack."""
        if self.is_empty():
            return None
        return self._items[-1]

    def size(self) -> int:
        return len(self._items)


class QuanLyCongViec:
    def __init__(self):
        self.stack = Stack()

    def _tim_theo_ma_noi_bo(self, ma_cv: str):
        """Tìm công việc theo mã bằng các thao tác push/pop/peek của Stack."""
        temp = Stack()
        ket_qua = None

        while not self.stack.is_empty():
            cv = self.stack.peek()
            if cv.ma_cv.lower() == ma_cv.lower():
                ket_qua = cv
            temp.push(self.stack.pop())

        while not temp.is_empty():
            self.stack.push(temp.pop())

        return ket_qua

    def them_cong_viec(self):
        print("\n--- THÊM MỚI CÔNG VIỆC ---")
        ma_cv = input("Nhập mã công việc: ").strip()
        if not ma_cv:
            print("Mã công việc không được để trống!")
            return
        if self._tim_theo_ma_noi_bo(ma_cv) is not None:
            print(f"Mã công việc '{ma_cv}' đã tồn tại!")
            return

        ten_cv = input("Nhập tên công việc: ").strip()
        ngay_thuc_hien = input("Nhập ngày thực hiện (dd/mm/yyyy): ").strip()
        trang_thai = input("Nhập trạng thái (VD: Chưa làm / Đang làm / Hoàn thành): ").strip()

        cv = CongViec(ma_cv, ten_cv, ngay_thuc_hien, trang_thai)
        self.stack.push(cv)
        print("Thêm công việc thành công!")

    def hien_thi_tat_ca(self):
        print("\n--- DANH SÁCH CÔNG VIỆC (TỪ ĐỈNH STACK XUỐNG ĐÁY) ---")
        if self.stack.is_empty():
            print("Danh sách công việc đang trống.")
            return

        temp = Stack()
        stt = 1
        while not self.stack.is_empty():
            cv = self.stack.pop()
            print(f"{stt}. {cv}")
            temp.push(cv)
            stt += 1

        while not temp.is_empty():
            self.stack.push(temp.pop())

    def tim_kiem_theo_ma(self):
        print("\n--- TÌM KIẾM CÔNG VIỆC THEO MÃ ---")
        if self.stack.is_empty():
            print("Danh sách công việc đang trống.")
            return

        ma_cv = input("Nhập mã công việc cần tìm: ").strip()
        ket_qua = self._tim_theo_ma_noi_bo(ma_cv)
        if ket_qua:
            print("Tìm thấy công việc:")
            print(ket_qua)
        else:
            print(f"Không tìm thấy công việc có mã '{ma_cv}'.")

    def tim_kiem_theo_ten(self):
        print("\n--- TÌM KIẾM CÔNG VIỆC THEO TÊN ---")
        if self.stack.is_empty():
            print("Danh sách công việc đang trống.")
            return

        tu_khoa = input("Nhập tên công việc cần tìm: ").strip().lower()
        temp = Stack()
        ket_qua = []

        while not self.stack.is_empty():
            cv = self.stack.pop()
            if tu_khoa in cv.ten_cv.lower():
                ket_qua.append(cv)
            temp.push(cv)

        while not temp.is_empty():
            self.stack.push(temp.pop())

        if ket_qua:
            print(f"Tìm thấy {len(ket_qua)} công việc:")
            for idx, cv in enumerate(ket_qua, start=1):
                print(f"{idx}. {cv}")
        else:
            print(f"Không tìm thấy công việc nào có tên chứa '{tu_khoa}'.")

    def cap_nhat_cong_viec(self):
        print("\n--- CẬP NHẬT THÔNG TIN CÔNG VIỆC ---")
        if self.stack.is_empty():
            print("Danh sách công việc đang trống.")
            return

        ma_cv = input("Nhập mã công việc cần cập nhật: ").strip()
        temp = Stack()
        da_cap_nhat = False

        while not self.stack.is_empty():
            cv = self.stack.pop()
            if cv.ma_cv.lower() == ma_cv.lower() and not da_cap_nhat:
                print("Thông tin hiện tại:", cv)
                print("(Nhấn Enter nếu muốn giữ nguyên thông tin cũ)")

                ten_moi = input(f"Tên công việc mới [{cv.ten_cv}]: ").strip()
                ngay_moi = input(f"Ngày thực hiện mới [{cv.ngay_thuc_hien}]: ").strip()
                trang_thai_moi = input(f"Trạng thái mới [{cv.trang_thai}]: ").strip()

                if ten_moi:
                    cv.ten_cv = ten_moi
                if ngay_moi:
                    cv.ngay_thuc_hien = ngay_moi
                if trang_thai_moi:
                    cv.trang_thai = trang_thai_moi

                da_cap_nhat = True
                print("Cập nhật thành công!")
            temp.push(cv)

        while not temp.is_empty():
            self.stack.push(temp.pop())

        if not da_cap_nhat:
            print(f"Không tìm thấy công việc có mã '{ma_cv}'.")


def hien_thi_menu():
    print("\n--------------- QUẢN LÝ CÔNG VIỆC -----------------")
    print("1. Thêm mới 1 công việc")
    print("2. Hiển thị tất cả công việc")
    print("3. Tìm kiếm công việc theo mã công việc")
    print("4. Tìm kiếm công việc theo tên công việc")
    print("5. Cập nhật thông tin công việc")
    print("6. Thoát.")


def main():
    ql = QuanLyCongViec()

    while True:
        hien_thi_menu()
        lua_chon = input("Nhập lựa chọn của bạn (1-6): ").strip()

        if lua_chon == "1":
            ql.them_cong_viec()
        elif lua_chon == "2":
            ql.hien_thi_tat_ca()
        elif lua_chon == "3":
            ql.tim_kiem_theo_ma()
        elif lua_chon == "4":
            ql.tim_kiem_theo_ten()
        elif lua_chon == "5":
            ql.cap_nhat_cong_viec()
        elif lua_chon == "6":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 6.")


if __name__ == "__main__":
    main()

