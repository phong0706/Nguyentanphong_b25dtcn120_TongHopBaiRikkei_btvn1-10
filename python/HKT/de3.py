class CourseRegistration:
    def __init__(self, id, student_name, course_name, tuition_fee, discount, extra_fee):
        self.id = id
        self.student_name = student_name
        self.course_name = course_name
        self.tuition_fee = tuition_fee
        self.discount = discount
        self.extra_fee = extra_fee
        self.total_fee = 0.0
        self.fee_type = ""
        self.calculate_total_fee()
        self.classify_fee()

    def calculate_total_fee(self):
        self.total_fee = self.tuition_fee - self.discount + self.extra_fee
        if self.total_fee < 0:
            self.total_fee = 0.0

    def classify_fee(self):
        if self.total_fee < 3000000:
            self.fee_type = "Thấp"
        elif self.total_fee < 7000000:
            self.fee_type = "Trung bình"
        elif self.total_fee < 15000000:
            self.fee_type = "Cao"
        else:
            self.fee_type = "Rất cao"


class CourseRegistrationManager:
    def __init__(self):
        self.registrations = []

    def find_by_id(self, id):
        for reg in self.registrations:
            if reg.id == id:
                return reg
        return None

    def add_registration(self, reg):
        self.registrations.append(reg)

    def print_table(self, registrations_list):
        print("-" * 150)
        print(f"| {'Mã ĐK':<10} | {'Họ tên học viên':<25} | {'Tên khóa học':<25} | {'Học phí gốc':<15} | {'Giảm giá':<12} | {'Phụ phí':<12} | {'Tổng học phí':<15} | {'Phân loại':<12} |")
        print("-" * 150)
        for reg in registrations_list:
            print(f"| {reg.id:<10} | {reg.student_name:<25} | {reg.course_name:<25} | {reg.tuition_fee:<15,.0f} | {reg.discount:<12,.0f} | {reg.extra_fee:<12,.0f} | {reg.total_fee:<15,.0f} | {reg.fee_type:<12} |")
        print("-" * 150)

    def show_all(self):
        if not self.registrations:
            print("Danh sách đăng ký khóa học đang rỗng!")
            return
        self.print_table(self.registrations)

    def update_registration(self, id, tuition_fee, discount, extra_fee):
        reg = self.find_by_id(id)
        if reg:
            reg.tuition_fee = tuition_fee
            reg.discount = discount
            reg.extra_fee = extra_fee
            reg.calculate_total_fee()
            reg.classify_fee()
            return True
        return False

    def delete_registration(self, id):
        reg = self.find_by_id(id)
        if reg:
            self.registrations.remove(reg)
            return True
        return False

    def search_registrations(self, keyword):
        keyword = keyword.lower().strip()
        results = []
        for reg in self.registrations:
            if (keyword in reg.id.lower() or 
                keyword in reg.student_name.lower() or 
                keyword in reg.course_name.lower()):
                results.append(reg)
        return results

    def statistics(self):
        stats = {"Thấp": 0, "Trung bình": 0, "Cao": 0, "Rất cao": 0}
        for reg in self.registrations:
            if reg.fee_type in stats:
                stats[reg.fee_type] += 1
        return stats


def get_non_empty_string(prompt_str):
    while True:
        val = input(prompt_str).strip()
        if val:
            return val
        print("Trường này không được để trống!")


def get_positive_float(prompt_str):
    while True:
        try:
            val = float(input(prompt_str))
            if val >= 0:
                return val
            print("Giá trị phải lớn hơn hoặc bằng 0!")
        except ValueError:
            print("Vui lòng nhập số hợp lệ!")


def display_menu():
    print("\n================ MENU ================")
    print("1. Hiển thị danh sách đăng ký khóa học")
    print("2. Thêm đăng ký khóa học mới")
    print("3. Cập nhật học phí")
    print("4. Xóa đăng ký khóa học")
    print("5. Tìm kiếm đăng ký")
    print("6. Thoát")
    print("=======================================")


def main():
    manager = CourseRegistrationManager()

    while True:
        display_menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()

        if choice == "1":
            manager.show_all()

        elif choice == "2":
            while True:
                id = get_non_empty_string("Nhập mã đăng ký: ")
                if manager.find_by_id(id):
                    print("Mã đăng ký đã tồn tại! Vui lòng nhập mã khác.")
                else:
                    break

            student_name = get_non_empty_string("Nhập họ tên học viên: ")
            course_name = get_non_empty_string("Nhập tên khóa học: ")
            tuition_fee = get_positive_float("Nhập học phí gốc: ")

            while True:
                discount = get_positive_float("Nhập giảm giá: ")
                if discount <= tuition_fee:
                    break
                print("Giảm giá không được lớn hơn học phí gốc!")

            extra_fee = get_positive_float("Nhập phụ phí: ")

            new_reg = CourseRegistration(id, student_name, course_name, tuition_fee, discount, extra_fee)
            manager.add_registration(new_reg)
            print("Thêm đăng ký khóa học thành công!")

        elif choice == "3":
            id = get_non_empty_string("Nhập mã đăng ký cần cập nhật: ")
            reg = manager.find_by_id(id)
            if not reg:
                print("Không tìm thấy đăng ký khóa học cần cập nhật!")
            else:
                tuition_fee = get_positive_float("Nhập học phí gốc mới: ")
                while True:
                    discount = get_positive_float("Nhập giảm giá mới: ")
                    if discount <= tuition_fee:
                        break
                    print("Giảm giá không được lớn hơn học phí gốc!")
                extra_fee = get_positive_float("Nhập phụ phí mới: ")

                if manager.update_registration(id, tuition_fee, discount, extra_fee):
                    print("Cập nhật học phí thành công!")

        elif choice == "4":
            id = get_non_empty_string("Nhập mã đăng ký cần xóa: ")
            reg = manager.find_by_id(id)
            if not reg:
                print("Không tìm thấy đăng ký khóa học cần xóa!")
            else:
                confirm = input("Bạn có chắc muốn xóa đăng ký khóa học này không? (Y/N): ").strip().upper()
                if confirm == "Y":
                    if manager.delete_registration(id):
                        print("Xóa đăng ký khóa học thành công!")
                elif confirm == "N":
                    print("Đã hủy thao tác xóa!")
                else:
                    print("Lựa chọn không hợp lệ!")

        elif choice == "5": 
            if not manager.registrations:
                print("Danh sách đăng ký khóa học đang rỗng! Không thể tìm kiếm.")
            else:
                keyword = get_non_empty_string("Nhập từ khóa tìm kiếm (Mã ĐK, Tên học viên, Tên khóa học): ")
                results = manager.search_registrations(keyword)
                if results:
                    print(f"\nTìm thấy {len(results)} kết quả phù hợp với từ khóa '{keyword}':")
                    manager.print_table(results)
                else:
                    print(f"Không tìm thấy đăng ký nào phù hợp với từ khóa '{keyword}'!")
        
        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý khóa học!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn lại.")

if __name__ == "__main__":
    main()