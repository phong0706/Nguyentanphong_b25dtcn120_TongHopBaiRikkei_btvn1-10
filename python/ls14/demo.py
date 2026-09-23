grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]
good_book = [
    {"id": "SV03", "name": "Nguyễn Văn C", "info": (8.3, 7.0)},
    {"id": "SV04", "name": "Trần Thị D", "info": (9.5, 9.0)}
]

teacher = 'Nguyen Quang AN'
# students = [
#     {"id": "SV00", "name": "Nguyễn Văn C", "info": (8.3, 7.0)},
#     {"id": "SV04", "name": "Trần Thị D", "info": (9.5, 9.0)}
# ]

def print_student(students):
    for student in students:
        print(student)
        print(f'điểm trung bình là: {avg_score(student)}')

def avg_score(student):
    first_score,second_score = student['info']
    avg=(first_score+second_score)/2
    return avg
print_student(grade_book)
print_student(good_book)
print(teacher)