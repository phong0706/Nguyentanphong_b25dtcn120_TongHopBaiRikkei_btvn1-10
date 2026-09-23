def display_students(students):
    if not students:
        print('Danh sách sinh viên rỗng')
        return
    print('===== DANH SÁCH SINH VIÊN HIỆN TẠI =====')
    print(f"{'Mã sinh viên':<12} | {'Tên sinh viên':<25} | {'Điểm Toán':<9} | {'Điểm Lý':<9} | {'Điểm Hóa':<9} | {'Điểm TB':<9} | {'Học lực':<9}")
    print('-' *100)
    
    for s in students:
        students_id = s['id']
        students_name = s['name']
        students_math = s['math']
        students_physics = s['physics']
        students_chemistry = s['chemistry']
        students_avg = float(s['avg'])
        students_rank = s['rank']
        
        print(f'{students_id:<12} | {students_name:<25} | {students_math:<9.1f} | {students_physics:<9.1f} | {students_chemistry:<9.1f} | {students_avg:<9.2f} | {students_rank:<9}')
        print('-' *100)
        
def add_students(students):
    print('Tiếp nhận sinh viên mới')
    students_id = input('Vui lòng nhập mã sinh viên: ').strip().upper()
    
    for s in students:
        if s['id'] == students_id:
            print('Mã sinh viên trùng!')
            return
        name = input('Nhập tên sinh viên mới: ')
        try:
            math = float(input('Nhập điểm Toán: '))
            physics = float(input('Nhập điểm Lý: '))
            chemistry = float(input('Nhập điểm Hóa: '))
        except ValueError:
            print('VUi lòng nhập điểm là số thực !')
            return
        
        avg = (math + physics + chemistry) / 3
        rank = tinh_hoc_luc(avg)
        
        new_students = {
            'id': students_id,
            'name': name,
            'math': math,
            'physics': physics,
            'chemistry': chemistry,
            'avg': avg,
            'rank': rank
        }
        students.append(new_students)
        print(f'Đã thêm sinh viên {name} thành công !')

def tinh_hoc_luc(avg):
    if avg >= 8:
        return 'Giỏi'
    elif avg >= 6.5:
        return 'Khá'
    elif avg >= 5:
        return "Trung Bình"
    else:
        return 'Yếu'

def main():
    students = [
        {
            'id': 'SV001',
            'name': 'Nguyen Van A',
            'math': 8.5,
            'physics': 7.0,
            'chemistry': 9.0,
            'avg': 8.17,
            'rank': 'Giỏi'
        }
    ]
    
    while True:
        print('====== HỆN THỐNG QUẢN LÝ SINH VIÊN ======')
        print('1. Hiển thị danh sách sinh viên')
        print('2. Tiếp nhận sinh viên')
        print('3. Cập nhật kết quả học tập')
        print('4. Xóa sinh viên')
        print('5. Tìm kiếm sinh viên')
        print('6. Thống kê điểm TB')
        print('7. Phân loại học lực')
        print('8. Thoát')
        print('===========================================')
            
        try:
            choice = int(input('Vui lòng nhập lựa chọn của bạn: '))
        except ValueError:
            print('Chỉ được nhập số !!!')
            continue
        
        match choice:
            case 1:
                display_students(students)
            case 2:
                add_students(students)

main()