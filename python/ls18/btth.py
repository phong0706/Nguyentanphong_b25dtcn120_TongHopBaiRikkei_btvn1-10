def display_list_student(students):
    if not students:
        print('Danh sách sinh viên rỗng !')
        return
    print('========= Danh sách sinh viên ===========')
    print(f"{'Mã sinh viên':<12} | {'Tên sinh viên':<25} | {'Điểm toán':<9} | {'Điểm Lý':<9} | {'Điểm hóa':<9} | {'Điểm TB':<9} | {'Học lực':<9}")
    print('-' *100)
    
    for s in students:
        students_id = s['id']
        students_name = s['name']
        students_match = s['match']
        students_physic = s['physic']
        students_chemistry = s['chemistry']
        students_avg = float(s['avg'])
        students_rank = s['rank']
        
        print(f'{students_id:<12} | {students_name:<25} | {students_match:<9.1f} | {students_physic:<9.1f} | {students_chemistry:<9.1f} | {students_avg:<9.2f} | {students_rank:<9}')
        print('-' *100)
        
def add_student(students):
    print('TIẾP NHẬN SINH VIÊN MỚI')
    students_id = input("Nhập mã sinh viên mới: ").strip().upper()

    for s in students:
        if s['id'] == students_id:
            print('Lỗi. Mã sinh viên này đã có trong hệ thống !')
            return
        name = input('Vui lòng nhập tên sinh viên mới: ').strip()
        try:
            match = float(input('Nhập điểm toán mới: '))
            physic = float(input('Nhập điểm lý mới: '))
            chemistry = float(input('Nhập điểm hóa mới: '))
        except ValueError:
            print("Điểm phải là số thực !")
            return
        
        avg = (match + physic + chemistry) / 3
        rank = tinh_hoc_luc(avg)
        
        new_students = {
            'id': students_id,
            'name': name,
            'match': match,
            'physic': physic,
            'chemistry': chemistry,
            'avg': avg,
            'rank': rank
        }
        students.append(new_students)
        print(f'Đã thêm sinh viên {name} thành công !')
        
def update_students(students):
    print('==== CẬP NHẬT KẾT QUẢ HỌC TẬP ====')
    students_id = input('Nhập mã sinh viên cần cập nhật: ').strip().upper()
    
    for s in students:
        if s["id"] == students_id:
            print(f'Tìm thấy mã sinh viên tại tên {s['name']}')
            try:
                match = float(input('Vui lòng nhập điểm toán: '))
                physic = float(input('Vui lòng nhập điểm lý: '))
                chemistry = float(input('Vui lòng nhập điểm hóa: '))
            except ValueError:
                print('Điểm số phải là số thực !')
            
            s['match']= match
            s['physic']= physic
            s['chemistry']= chemistry
            s['avg']= (match + physic + chemistry) / 3
            s['rank']= tinh_hoc_luc(s['avg'])
            print('Đã cập nhật điểm và học lực thành công !')
            return
    
def delete_students(students):
    print('==== XÓA SINH VIÊN ====')
    students_id = input('Vui lòng nhập mã sinh viên cần xóa: ').strip().upper()
    
    for s in students:
        if s['id'] == students_id:
            students.remove(s)
            print(f'Đã xóa sinh viên có mã {students_id} thành công !')
            return

def search_students(students):
    print('==== TÌM KIẾM SINH VIÊN ====')
    keyword = input('Vui lòng nhập mã sinh viên cần tìm: ').strip().lower()
    
    results =[]
    for s in students:
        if keyword in s['id'].lower() or keyword in s['name'].lower():
            results.append(s)
    if results:    
        print(f'Đã tìm thấy {len(results)} kết quả tương thích')
        display_list_student(results)
    else:
        print('Không tìm thấy mã or tên sinh viên tương thích !')     
        
def classify_students(students):
        print('==== PHÂN LOẠI HỌC LỰC SINH VIÊN ====')
        
        if not students:
            print('Danh sách sinh viên rỗng. Không thể rà soát !!')
            return
        for s in students:
            s['rank'] = tinh_hoc_luc(s['avg'])
        print('Đã rà soát sinh viên thành công !')
        display_list_student(students)
            
def tinh_hoc_luc(avg):
    if avg >= 8.0:
        return 'Giỏi'
    elif avg >=6.5:
        return 'Khá'
    elif avg >=5:
        return 'Trung Bình'
    else:
        return'Yếu'
    
def main():
    students = [
        {
        'id': 'SV001',
        'name': 'Nguyen Van An',
        'match': 8.5,
        'physic': 7.0,
        'chemistry': 9.0,
        'avg': 8.17,
        'rank': 'Giỏi'
        }
        
    ]
    
    while True:
        print('''
              ====== Hệ Thống Quản Lý Sinh Viên =======
              1. Hiển thị danh sách sinh viên
              2. Tiếp nhận sinh viên
              3. Cập nhật kết quả học tập
              4. Xóa sinh viên
              5. Tìm kiếm sinh viên
              6. Thống kê điểm TB
              7. Phân loại học lực
              8. Thoát
              =========================================
        ''')
        try:
            choice = int(input('Vui lòng nhập lựa chọn của bạn: '))
        except ValueError:
            print('Lựa chọn phải là số !!')
            continue
        
        match choice:
            case 1:
                display_list_student(students)
            case 2:
                add_student(students)
            case 3:
                update_students(students)
            case 4:
                delete_students(students)
            case 5:
                search_students(students)
            case 7:
                classify_students(students)
            case 8:
                print('Đã thoát thành công !')
                break
            case _:
                print('Vui lòng chọn lại !')
    
main()
                