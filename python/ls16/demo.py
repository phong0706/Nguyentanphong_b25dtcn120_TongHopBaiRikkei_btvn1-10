grade_book = [
        {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
        {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
    ]
# name_list = grade_book[0]['name'].split()
# print(f'Họ: {name_list[0]}\n tên đệm: {name_list[1]}\n Tên: {name_list[2]}')
# full_name = ' '.join(name_list)
# print(full_name)

# Hàm in thông báo từng sinh viên
def print_student():
    print('---Danh sách sinh viên ---')
    for student in grade_book:
        student_id = student['id']
        # print(f'Mã sinh viên: {student['id']:<7} | Tên: {student['name']}')
        print('{id:<7} | {name:<20} | {info[0]:<10} | {info[1]:<10}'.format_map(student))
print_student()