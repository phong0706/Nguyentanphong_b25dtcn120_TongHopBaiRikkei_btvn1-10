students = ['Anh', 'Duong', 'An', 'Linh']
# Thêm vào cuối
students.append('Long')

# Thêm vào vị trí
students.insert(0, 'Dũng')

# Nối danh sách
# students.extend(['1','2','3'])
# students +=['4','5']

# sửa phần tử trong danh sách
# sửa sinh viên đầu tiên thành đã 'Đạt'
students[0] ='Đạt'

# Sửa sinh viên cuối cùng thành đạo
students[-1] = 'Đạo'
# Cách 2
students[len(students) -1] = 'Đạo'

# sửa sinh viên tên là Dương thành Son
duong_index = students.index('Duong')
students[duong_index] = 'Son'

# Xóa phần tử trong danh sách
# xóa theo giá trị

students.remove('1')

# xóa theo chỉ mục
students.pop(6)
# Xóa 1 phần danh sách
del students[6:8]


print(students)
print(students[0])
