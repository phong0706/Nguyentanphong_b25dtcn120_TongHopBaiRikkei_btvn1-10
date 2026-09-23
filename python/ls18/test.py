def tinh_hoc_luc(dtb):
    if dtb >= 8.0:
        return 'Giỏi'
    elif dtb >= 6.5:
        return 'Khá'
    elif dtb >= 5.0:
        return 'Trung bình'
    else:
        return 'Yếu'

def display_list_student(student_list):
    if not student_list:
        print('Danh sách sinh viên trống!')
        return
    print('\n====================== DANH SÁCH SINH VIÊN ======================')
    print(f"{'Mã SV':<7} | {'Tên Học Sinh':<18} | {'Điểm Toán':<9} | {'Điểm Lý':<8} | {'Điểm Hóa':<8} | {'ĐTB':<5} | {'Học lực':<8}")
    print('-' * 78)
    
    for s in student_list:
        student_id = s['id']
        student_name = s['name']
        student_math = s['match']
        student_physics = s['physics']
        student_chemistry = s['chemistry']
        student_avg = float(s['avg'])
        student_hoc_luc = s['academic_ability']
        
        print(f'{student_id:<7} | {student_name:<18} | {student_math:<9.1f} | {student_physics:<8.1f} | {student_chemistry:<8.1f} | {student_avg:<5.2f} | {student_hoc_luc:<8}')
    print('-' * 78)

def add_student(student_list):
    print('\n--- TIẾP NHẬN SINH VIÊN MỚI ---')
    student_id = input('Nhập mã sinh viên: ').strip().upper()
    
    for s in student_list:
        if s['id'] == student_id:
            print('Lỗi: Mã sinh viên này đã tồn tại trong hệ thống!')
            return
            
    name = input('Nhập họ tên sinh viên: ').strip()
    try:
        math = float(input('Nhập điểm Toán: '))
        physics = float(input('Nhập điểm Lý: '))
        chemistry = float(input('Nhập điểm Hóa: '))
    except ValueError:
        print('Lỗi: Điểm số phải là một số thực!')
        return
        
    avg = (math + physics + chemistry) / 3
    academic_ability = tinh_hoc_luc(avg)
    
    new_student = {
        'id': student_id,
        'name': name,
        'match': math,
        'physics': physics,
        'chemistry': chemistry,
        'avg': avg,
        'academic_ability': academic_ability
    }
    student_list.append(new_student)
    print(f'Thêm sinh viên "{name}" thành công!')

def update_student(student_list):
    print('\n--- CẬP NHẬT KẾT QUẢ HỌC TẬP ---')
    student_id = input('Nhập mã sinh viên cần cập nhật: ').strip().upper()
    
    for s in student_list:
        if s['id'] == student_id:
            print(f"Tìm thấy sinh viên: {s['name']}")
            try:
                math = float(input('Nhập điểm Toán mới: '))
                physics = float(input('Nhập điểm Lý mới: '))
                chemistry = float(input('Nhập điểm Hóa mới: '))
            except ValueError:
                print('Lỗi: Điểm số phải là số!')
                return
                
            s['match'] = math
            s['physics'] = physics
            s['chemistry'] = chemistry
            s['avg'] = (math + physics + chemistry) / 3
            s['academic_ability'] = tinh_hoc_luc(s['avg'])
            print('Cập nhật điểm và học lực thành công!')
            return
            
    print('Không tìm thấy mã sinh viên này!')

def delete_student(student_list):
    print('\n--- XÓA SINH VIÊN ---')
    student_id = input('Nhập mã sinh viên cần xóa: ').strip().upper()
    
    for s in student_list:
        if s['id'] == student_id:
            student_list.remove(s)
            print(f'Đã xóa sinh viên có mã {student_id} thành công!')
            return
            
    print('Không tìm thấy mã sinh viên này!')

def search_student(student_list):
    print('\n--- TÌM KIẾM SINH VIÊN ---')
    keyword = input('Nhập mã hoặc tên sinh viên cần tìm: ').strip().lower()
    
    results = []
    for s in student_list:
        if keyword in s['id'].lower() or keyword in s['name'].lower():
            results.append(s)
            
    if results:
        print(f'Tìm thấy {len(results)} kết quả tương thích:')
        display_list_student(results)
    else:
        print('Không tìm thấy sinh viên nào khớp với từ khóa tìm kiếm!')

def main():
    student = [
       {
        'id': 'SV001',
        'name': 'Nguyen Van A',
        'match': 8.5,
        'physics': 7.0,
        'chemistry': 9.0,
        'avg': 8.17,
        'academic_ability': 'Giỏi'
       }
    ]

    while True:
        print('''
              === DANH SÁCH SINH VIÊN ====
            1. Hiển thị danh sách sinh viên
            2. Tiếp nhận sinh viên
            3. Cập nhật kết quả học tập
            4. Xóa sinh viên
            5. Tìm kiếm sinh viên
            6. Thống kê điểm TB
            7. Phân loại sinh viên
            8. Thoát
            ''')
        try:
            choice = input('Chọn chức năng (1-8): ')
        except ValueError:
            print('Lỗi: Vui lòng nhập lại một số từ 1 đến 8!')
            continue
            
        match choice:
            case 1:
                display_list_student(student)
            case 2:
                add_student(student)
            # case 3:
            #     update_student(student)
            # case 4:
            #     delete_student(student)
            # case 5:
            #     search_student(student)
            case 8:
                print(' Đã thoát chương trình thành công!')
                break
            case _:
                print('Chức năng nhập sai hoặc chưa được thiết lập!')
