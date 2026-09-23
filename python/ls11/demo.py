students = {
    'name': 'Long',
    'age': 19
}

# print(students.get('name'))

# thêm data
students['class'] = 'CNTT6'
# print(students)

# update
students['class'] = 'CNTT5'
# print(students)

# delete
age = students.pop('age')
# print(age)

#lap qa key
# for key in students.keys():
#     print(key)

# lặp qua value
# for value in students.values():
#     print(value)

# lặp lấy tất
for key,  value in students.items():
    print(f'{key} : {value}')