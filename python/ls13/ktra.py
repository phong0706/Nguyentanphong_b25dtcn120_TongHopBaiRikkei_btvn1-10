list_staff = [] 
id = 101 
staff_name = "" 
salary = "" 

while True: 
    print('\n QUẢN LÝ NHÂN SỰ - STAFF MANAGER') 
    print('1. Thêm nhân viên mới') 
    print('2. Danh sách nhân viên') 
    print('3. Tìm kiếm nhân viên (theo mã)') 
    print('4. Xóa nhân viên khỏi hệ thống') 
    print('5. Thoát chương trình') 
    
    try: 
        choice = int(input('Nhập lựa chọn của bạn: ')) 
    except ValueError: 
        print('Lựa chọn không được để trống và phải là số!') 
        continue 
        
    match choice: 
        case 1: 
            new_staff_name = input("Nhập tên nhân viên: ").strip() 
            if new_staff_name == "": 
                print("Lỗi: Tên nhân viên không được để trống. Vui lòng nhập lại!") 
                continue
                
            salary_input = input("Nhập mức lương: ").strip() 
            if salary_input == "": 
                print("Lỗi: Mức lương không được để trống. Vui lòng nhập lại!") 
                continue 
                
            try:
                salary = float(salary_input) 
                if salary <= 0: 
                    print("Lỗi: Mức lương phải là số dương (> 0). Vui lòng nhập lại!") 
                    continue
            except ValueError:
                print("Lỗi: Định dạng lương không hợp lệ (phải là số). Vui lòng nhập lại!") 
                continue
                
            list_staff_new = { 
                'id': id, 
                'name': new_staff_name, 
                'salary': salary 
            } 
            list_staff.append(list_staff_new) 
            print(f"Thông báo: Thêm nhân viên thành công! ID: [{id}]") 
            id += 1 
            
        case 2: 
            if not list_staff:
                print("Chưa có dữ liệu nhân sự!")
            else:
                print(f"{'ID':<10} | {'TÊN NHÂN VIÊN':<20} | {'MỨC LƯƠNG':<10}")
                print("-" * 50)
                for staff in list_staff:
                    print(f"{staff['id']:<10} | {staff['name']:<20} | {staff['salary']:<10}")
                    
        case 3: 
            try:
                search_id = int(input("Nhập ID cần tìm: "))
            except ValueError:
                print("ID phải là số!")
                continue
                
            found = False
            for staff in list_staff:
                if staff['id'] == search_id:
                    print(f"Thông tin chi tiết: {staff}")
                    found = True
                    break
            if not found:
                print(f"Không tìm thấy nhân viên có ID [{search_id}]!")
                
        case 4: 
            delete_id = int(input("Nhập ID cần xóa: "))
            if not round:
                print("ID phải là số!")
                continue
                
            found = False
            for staff in list_staff:
                if staff['id'] == delete_id:
                    list_staff.remove(staff)
                    print(f"Thông báo: Đã xóa nhân viên ID [{delete_id}] thành công!")
                    found = True
                    break
            if not found:
                print("Không tìm thấy nhân viên để xóa!")
            
        case 5: 
            print('Đã thoát chương trình !') 
            break 
            
        case _: 
            print('Vui lòng nhập từ 1-5 !')