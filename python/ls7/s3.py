raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn: ").strip()

    if choice == '1':
        print("\n--- DỮ LIỆU GỐC ---")
        print(raw_data)

    elif choice == '2':
        print("\n--- BÁO CÁO NHÂN SỰ ---")
        print(f"{'ID':<10} | {'HỌ VÀ TÊN':<20} | {'SỐ ĐIỆN THOẠI':<15} | {'PHÒNG BAN'}")
        print("-" * 65)
      
        employees = raw_data.split("|")
        
        for emp in employees:
            parts = emp.split(";")
            
            emp_id = parts[0].strip().upper()
            name = parts[1].strip().title()
            dept = parts[3].strip().upper()
            
            # Xử lý số điện thoại (Bẫy 1)
            phone = parts[2].strip().replace("-", "")
            if phone.isdigit():
                phone_display = "******" + phone[6:]
            else:
                phone_display = "Invalid Format"
                
            print(f"{emp_id:<10} | {name:<20} | {phone_display:<15} | {dept}")

    elif choice == '3':
        search_input = input("\nNhập mã nhân viên cần tìm: ").strip().upper() # Bẫy 2
        
        employees = raw_data.split("|")
        is_found = False
        
        for emp in employees:
            parts = emp.split(";")
            emp_id = parts[0].strip().upper()
            
            if emp_id == search_input:
                name = parts[1].strip().title()
                dept = parts[3].strip().upper()
                phone = parts[2].strip().replace("-", "")
                
                if phone.isdigit():
                    phone_display = "******" + phone[6:]
                else:
                    phone_display = "Invalid Format"
                    
                print("\n--- KẾT QUẢ TÌM KIẾM ---")
                print(f"ID: {emp_id}")
                print(f"Họ và tên: {name}")
                print(f"Số điện thoại: {phone_display}")
                print(f"Phòng ban: {dept}")
                
                is_found = True
                break
                
        if not is_found:
            print("Không tìm thấy nhân viên.")

    elif choice == '4':
        print("Thoát chương trình. Tạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        
# Input: * Dữ liệu hệ thống: Chuỗi raw_data chứa thông tin nhiều nhân viên, phân cách bằng |, các trường phân cách bằng ;.

# Tương tác người dùng: Biến choice (lựa chọn menu) và search_id (mã nhân viên cần tìm).

# Output: * Menu điều hướng lặp lại.

# Bảng báo cáo dữ liệu đã chuẩn hóa (căn lề thẳng hàng).

# Kết quả tìm kiếm hoặc các thông báo lỗi (nhập sai menu, không tìm thấy ID, sai định dạng số điện thoại)

# ĐỀ XUẤT GIẢI PHÁP
# Luồng chương trình: Sử dụng vòng lặp while True để giữ menu luôn chạy. Thoát vòng lặp bằng lệnh break khi chọn 4.

# Xử lý bẫy nhập liệu (Menu): Không ép kiểu int(choice) ngay để tránh lỗi sập chương trình nếu nhập chữ. 
# Dùng trực tiếp kiểu chuỗi (String) để kiểm tra (if choice == '1':).

# Bóc tách dữ liệu: * Dùng .split('|') để lấy mảng danh sách nhân viên.

# Dùng vòng lặp duyệt từng nhân viên, tiếp tục dùng .split(';') để lấy 4 trường thông tin (ID, Tên, SĐT, Phòng).

# Chuẩn hóa dữ liệu:

# Chung: Gọi .strip() cho mọi trường lấy ra để khử khoảng trắng 2 đầu.

# ID & Phòng ban: Gọi .upper() để in hoa toàn bộ.

# Họ tên: Gọi .title() để viết hoa chữ cái đầu.

# Số điện thoại: Gọi .replace("-", "") để xóa dấu gạch. Sau đó dùng .isdigit() 
# để check xem có phải 100% là số không. Nếu đúng -> Cắt chuỗi thay 6 số đầu bằng dấu * (vd: ****** + phone[6:]). 
# Nếu sai -> Gán bằng "Invalid Format".

# Tìm kiếm (Search): Áp dụng ép kiểu dữ liệu nhập vào thành in hoa và xóa khoảng trắng: search_id.strip().upper(), 
# sau đó đem so sánh == với ID đang duyệt để đảm bảo độ chính xác tuyệt đối.