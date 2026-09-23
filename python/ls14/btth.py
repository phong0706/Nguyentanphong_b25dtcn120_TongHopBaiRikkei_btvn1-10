def display_grades(book):
    print("--- BẢNG ĐIỂM HỌC SINH ---")
    print(f"{'Mã SV':<5} | {'Tên Học Sinh':<21} | {'Điểm Toán':<9} | {'Điểm Anh':<8} | {'ĐTB'}")
    print("-" * 61)

    for student in book:
        student_id = student["id"]
        student_name = student["name"]
        math_score = student["info"][0]
        english_score = student["info"][1]
        average_score = (math_score + english_score) / 2

        print(f"{student_id:<5} | {student_name:<21} | {math_score:<9.1f} | {english_score:<8.1f} | {average_score:.2f}")

    print("-" * 61)
    
def add_student(book):
    input_id = input('Nhập mã sinh viên mới: ')
    
    check = False
    for student in book:
        if student['id'] == input_id:
            print(f'Lỗi: Mã học sinh {input_id} đã tồn tại! Vui lòng nhập mã khác.')
            check = True
            break
            
    if not check:
        input_name = input('Nhập tên sinh viên: ')
        try:
            input_math = float(input('Nhập điểm toán: '))
            input_eng = float(input('Nhập điểm Anh: '))
            
            new_student = {
                'id': input_id,
                'name': input_name,
                'info': (input_math, input_eng)
            }
            book.append(new_student)
            print(f'Thành công: Đã thêm học sinh {input_id} vào hệ thống!')
        except ValueError:
            print('Lỗi: Điểm phải là số hợp lệ!')
        
def update_scores(book):
    input_id = input('Nhập mã học sinh cần cập nhật: ')
        
    is_found = False
    for student in book:
        if student['id'] == input_id:
            try:
                new_math = float(input('Nhập điểm Toán mới: '))
                new_eng = float(input('Nhập điểm Anh mới: '))
                    
                student['info'] = (new_math, new_eng)
                print(f'Thành công: Đã cập nhật điểm cho học sinh {input_id}!')
                is_found = True
                break
            except ValueError:
                print('Lỗi: Điểm phải là số hợp lệ!')
                return
                    
    if not is_found:
        print('Không tìm thấy mã học sinh này!')

def delete_student(book):
    input_id = input('Nhập mã học sinh cần xóa: ')
    
    is_found = False
    for student in book:
        if student['id'] == input_id:
            book.remove(student)
            print(f'Thành công: Đã xóa hồ sơ học sinh {input_id} khỏi hệ thống!')
            is_found = True
            break
            
    if not is_found:
        print('Lỗi: Không tìm thấy mã học sinh này!')

def main():
    grade_book = [
        {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
        {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
    ]

    while True:
        print('\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===')
        print('1. Xem bảng điểm học sinh')
        print('2. Thêm hồ sơ học sinh mới')
        print('3. Cập nhật điểm số')
        print('4. Xóa hồ sơ học sinh')
        print('5. Thoát chương trình')
        print('================================')
        
        try:
            choice = int(input('Chọn chức năng (1-5): '))
        except ValueError:
            print('Lỗi vui lòng nhập lại !')
            continue
        
        match choice:
            case 1:
                display_grades(grade_book)
            case 2:
                add_student(grade_book)
            case 3:
                update_scores(grade_book)
            case 4:
                delete_student(grade_book)
            case 5:
                print('Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!')
                break
            case _:
                print('Vui lòng nhập từ 1-5 !')
main()