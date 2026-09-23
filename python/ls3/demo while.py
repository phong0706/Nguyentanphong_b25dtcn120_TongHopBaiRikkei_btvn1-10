# user_input = input('Nhập số bất kì: ')
# # Đến bao giờ người dùng nhập 0 thì dừng vòng lặp
# # Nếu nhập số khác thì in 'Chưa đúng'

# while user_input != '0':
#     print('Chưa đúng')
#     user_input = input('Nhập số bất kì: ')
    
# in ra thực hiện chức năng
# ---MENU---
# 1. nhập tên
# cho người dùng nhập tên và 'xin chào...'
# 2.xóa tên
# in 'tạm biệt ...', đặt tên thành chuỗi rỗng
# 3.thoát
# in 'thoát chương trình'

choice = ''
user_name = ""

while choice != '3':
    print("---MENU---")
    print("1. nhập tên")
    print("2. xóa tên")
    print("3. thoát")
    
    choice = input("Lựa chọn của bạn: ")
    
    match choice:
        case '1':
            user_name = input("Nhập tên: ")
            print(f"xin chào {user_name}")
        case '2':
            print(f"tạm biệt {user_name}")
            user_name = ""
        case '3':
            print("thoát chương trình")
        
