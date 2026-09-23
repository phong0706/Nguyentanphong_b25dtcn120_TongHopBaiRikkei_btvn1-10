# frist_num = int (input('Nhập só thứ 1: '))
# second_num = int (input('Nhập số thứ 2: '))

#Nếu số thứ 1 > số thứ 2 thì in ra hiệu 2 số
# Nuế số thứ 1 < thứ 2 thì in ra tổng 2 số
# Nếu số 2 bwafng nhau thì in ra tích 2 số

# if frist_num < second_num:
#     print(f'Tổng 2 số: {frist_num - second_num}')
# else frist_num > second_num:
#     print(f'Hiệu 2 số: {frist_num + second_num}')
# else:
#     print(f'Tích 2 số: {frist_num * second_num}')

# Neeis số thứ 1 = 1, in 'Xin chào'
# Nếu số thứ 1 = 2, in 'Tạm biệt'
# Nếu số thứ 1 = 0, in 'Thoát'
# Các trường hợp còn lại, in 'Lỗi'
# match frist_num:
#     case 1:
#         print('Xin chào')
#     case 2:
#         print('Tạm biệt')
#     case 0:
#         print('Thoát')
#     case _:
#         print('Lỗi')
        
math_core = float(input('Nhập điểm toán: '))
physic_core = float(input('Nhập điểm Lý: ')) 
lit_core = float(input('Nhập điểm văn: '))

# Nếu 1 trong 3 điểm < 5, in 'Thi lại'
# Nếu trên cả 2 < 5, in 'Học lại'
# Nếu cả 3 điểm > 5, in 'Qua môn'

# Cách 1: Đếm số lượng  < 5
# In kết quả dựa trên số lượng đếm được

count_under_five = 0
if math_core < 5:
    count_under_five += 1
if physic_core < 5:
    count_under_five += 1
if lit_core < 5:
    count_under_five += 1
if count_under_five == 0:
    print("Qua môn")
elif count_under_five == 1:
    print('Thi Lai')
else:
    print('Hoc lai')