danh_sach_nhan_vien = []
id_hien_tai = 101

def them_nhan_vien_moi():
    global id_hien_tai
    print("\n--- [Chức năng 1] Thêm nhân viên mới ---")
    
    while True:
        ten = input("Nhập tên nhân viên: ").strip()
        if ten == "":
            print("Lỗi: Tên nhân viên không được để trống. Vui lòng nhập lại!")
        else:
            break
            
    while True:
        try:
            luong_input = input("Nhập mức lương: ").strip()
            if luong_input == "":
                print("Lỗi: Mức lương không được để trống. Vui lòng nhập lại!")
                continue
                
            luong = float(luong_input)
            if luong <= 0:
                print("Lỗi: Mức lương phải là số dương (> 0). Vui lòng nhập lại!")
            else:
                break
        except ValueError:
            print("Lỗi: Định dạng lương không hợp lệ (phải là số). Vui lòng nhập lại!")
            
    nhan_vien_moi = {
        'id': id_hien_tai,
        'name': ten,
        'salary': luong
    }
    danh_sach_nhan_vien.append(nhan_vien_moi)
    
    print(f"Thông báo: Thêm nhân viên thành công! ID: [{id_hien_tai}]")
    id_hien_tai += 1

def main():
    while True:
        print("\n=======================================")
        print("     QUẢN LÝ NHÂN SỰ - STAFF MANAGER")
        print("=======================================")
        print("1. Thêm nhân viên mới")
        print("2. Danh sách nhân viên (Chưa triển khai)")
        print("3. Tìm kiếm nhân viên theo mã (Chưa triển khai)")
        print("4. Xóa nhân viên khỏi hệ thống (Chưa triển khai)")
        print("5. Thoát chương trình")
        print("=======================================")
        
        luon_chon = input("Chọn chức năng (1-5): ").strip()
        
        if luon_chon == "1":
            them_nhan_vien_moi()
        elif luon_chon == "2":
            print("\nTính năng Danh sách nhân viên đang phát triển.")
        elif luon_chon == "3":
            print("\nTính năng Tìm kiếm nhân viên đang phát triển.")
        elif luon_chon == "4":
            print("\nTính năng Xóa nhân viên đang phát triển.")
        elif luon_chon == "5":
            print("\nĐã thoát chương trình. Tạm biệt!")
            break
        else:
            print("\nLựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 5.")

if __name__ == "__main__":
    main()