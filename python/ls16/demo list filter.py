grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (9.0, 9.0)}
]

# Lọc ra danh sách sinh viên có điểm trung bình > 8
# DÙng vòng lặp for
good_students = []
for student in grade_book:
    avg = (student["info"][0] + student["info"][1]) / 2
    if avg > 8:
        good_students.append(student['name'])
        
print(good_students)

# Dùng hàm filter
def check_avg(student):
    avg = (student['info'][0] + student['info'][1]) / 2
    return avg > 8
good_students = list(filter(check_avg, grade_book))
print(good_students)