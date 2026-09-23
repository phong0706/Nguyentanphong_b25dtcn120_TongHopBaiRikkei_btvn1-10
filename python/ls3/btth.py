while True:
    num_employees = int(input("Nhập số lượng nhân viên: "))
    
    for i in range(num_employees):
        print(f"\nNhân viên {i + 1}")
        emp_name = input("Tên nhân viên: ")
        work_days = int(input("Số ngày đi làm: "))
        
        print("Thông tin nhân viên:")
        print(f"Tên: {emp_name}")
        print(f"Số ngày đi làm: {work_days}")
        
        if work_days >= 20:
            print("Nhân viên chuyên cần tốt")
        else:
            print("Cần cải thiện chuyên cần")
            
    print()
    choice = input("Tiếp tục chương trình? (y/n): ")
    
    if choice == 'n':
        print("Chương trình kết thúc")
        break
    
    print()