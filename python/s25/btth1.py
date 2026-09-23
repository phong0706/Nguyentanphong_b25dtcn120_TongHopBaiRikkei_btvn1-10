from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, employee_id, name):
        self.employee_id = employee_id
        self.name = name

    @abstractmethod
    def calculate_salary(self):
        pass

    def display_info(self):
        print(f"Mã: {self.employee_id} - Tên: {self.name} - Chức vụ: {self.__class__.__name__}")

class FullTimeEmployee(Employee):
    def __init__(self, employee_id, name, base_salary, bonus):
        super().__init__(employee_id, name)
        self.base_salary = base_salary
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, employee_id, name, working_hours, hourly_rate):
        super().__init__(employee_id, name)
        self.working_hours = working_hours
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.working_hours * self.hourly_rate

class InternEmployee(Employee):
    def __init__(self, employee_id, name, allowance):
        super().__init__(employee_id, name)
        self.allowance = allowance

    def calculate_salary(self):
        return self.allowance

employees = [
    FullTimeEmployee("E001", "Nguyen Van A", 15000000, 3000000),
    PartTimeEmployee("E002", "Tran Thi B", 80, 50000),
    InternEmployee("E003", "Le Van C", 3000000)
]

while True:
    print('=== EMPLOYEE SALARY MANAGER ===')
    print('1.Xem danh sách nhân viên')
    print('2.Tính lương toàn bộ nhân viên')
    print('3.Thoát chương trình')
    try:
        choice = int(input("Chọn chức năng (1-3): "))
    except ValueError:
        print("Vui lòng chọn từ 1 đến 3.")
        continue
    if choice == 1:
        for emp in employees:
            emp.display_info()
    elif choice == 2:
        for emp in employees:
            print(f"Nhân viên: {emp.name} - Lương: {emp.calculate_salary()}")
    elif choice == 3:
        print('Cảm ơn bạn đã sử dụng Employee Salary Manager')
        break