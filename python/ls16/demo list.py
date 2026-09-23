grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]


student_names = []


for student in grade_book:
    student_names.append(student["name"])

print(student_names)

# Dùng hàm map thường
def get_name(student):
    return student['name']
student_names = list(map(get_name, grade_book))
print(student_names)

# dùng hàm lambda

student_names = list(map(lambda student: student['name'], grade_book))
print(student_names)

# Dùng list comprehension ( NÊN HỌC)
student_names = [student['name'] for student in grade_book]
print(student_names)

# Lấy ra danh sách chỉ chứa tên sinh viên, tất cả tên cả tên được viết thường
normal_names = [student['name'].lower() for student in grade_book]
print(normal_names)

# lấy ra danh sách chỉ chứa tên, không chứa họ và tên đệm
names_only = [s['name'].split()[-1] for s in grade_book]
print(names_only)