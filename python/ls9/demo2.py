# Duyệt danh sách
students = ['Anh', 'Diep', 'Le', 'Trung']
for students in students:
    print(students)
# 1. ANh
# 2. Diệp
# ....
for i, students in enumerate(students):
    print(f'{i+1}. {students}')