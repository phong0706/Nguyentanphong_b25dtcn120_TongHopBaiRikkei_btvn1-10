class Student:
    def __init__(self, id, name, phone):
        self.id = id
        self.name = name
        self.phone = phone

    def say_hello(self):
        print(f'Xin chào, tôi là {self.name}')
    
    def check_phone(seft):
        if len(seft.phone) < 10:
            print('Số điện thoại không hợp lệ')
            return False
        return True
        
# student1 = Student(2, 'Phong', '0961730388')
# print(student1.name)
# student1.say_hello()

phone = input('Nhập số điện thoại: ')
if Student.check_phone(phone):
    new_student = Student(2, 'Phong', phone)