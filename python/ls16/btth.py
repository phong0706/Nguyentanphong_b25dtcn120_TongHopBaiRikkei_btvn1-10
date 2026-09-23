def display_inventory(inventory):
    if not inventory:
        print("Kho máu hiện chưa có túi máu nào.")
        return
        
    print("--- DANH SÁCH KHO MÁU ---")
    print("Mã Túi | Người Hiến       | Nhóm Máu | Thể Tích | Ngày Hết Hạn")
    print("-" * 62)
    
    total_volume = 0
    for bag in inventory:
        parts = bag.split("-")
        print(f"{parts[0]:<7}| {parts[1]:<17}| {parts[2]:<9}| {parts[3] + ' ml':<9}| {parts[4]}")
        total_volume += int(parts[3])
        
    print("-" * 62)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")

def add_blood_bag(inventory):
    print("--- NHẬP TÚI MÁU MỚI ---")
    b_id = input("Nhập mã túi máu mới: ").strip().upper()
    if not b_id:
        print("Lỗi: Mã túi máu không được để trống!")
        return
        
    for bag in inventory:
        if bag.split("-")[0] == b_id:
            print(f"Lỗi: Mã túi máu {b_id} đã tồn tại! Vui lòng nhập mã khác.")
            return

    b_name = input("Nhập tên người hiến: ").strip().title()
    if not b_name:
        print("Lỗi: Tên người hiến không được để trống!")
        return

    b_type = input("Nhập nhóm máu: ").strip().upper()
    
    b_vol_str = input("Nhập thể tích (ml): ").strip()
    if not b_vol_str.isdigit() or int(b_vol_str) <= 0:
        print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    b_date = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()
    
    new_bag = "-".join([b_id, b_name, b_type, b_vol_str, b_date])
    inventory.append(new_bag)
    print(f"Thành công: Đã nhập túi máu {b_id} vào kho!")

def update_expiry(inventory):
    print("--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")
    b_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()
    if not b_id:
        print("Lỗi: Mã túi máu không được để trống!")
        return
        
    for i in range(len(inventory)):
        parts = inventory[i].split("-")
        if parts[0] == b_id:
            new_date = input("Nhập ngày hết hạn mới: ").strip()
            parts[4] = new_date
            inventory[i] = "-".join(parts)
            print(f"Thành công: Đã cập nhật ngày hết hạn cho túi máu {b_id}!")
            return
            
    print(f"Lỗi: Không tìm thấy túi máu {b_id} trong kho!")

def remove_blood_bag(inventory):
    print("--- XUẤT / HỦY TÚI MÁU ---")
    b_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()
    if not b_id:
        print("Lỗi: Mã túi máu không được để trống!")
        return
        
    for i in range(len(inventory)):
        if inventory[i].split("-")[0] == b_id:
            inventory.pop(i)
            print(f"Thành công: Đã xuất túi máu {b_id} khỏi kho!")
            return
            
    print(f"Lỗi: Không tìm thấy túi máu {b_id} trong kho!")

def main():
    blood_inventory = [
        "BL001-Nguyen Van A-O+-250-31/12/2026",
        "BL002-Tran Thi B-A--350-15/11/2026",
        "BL003-Le Van C-AB+-250-20/10/2026"
    ]
    
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
        print("1. Xem danh sách túi máu trong kho")
        print("2. Nhập túi máu mới")
        print("3. Gia hạn / Sửa ngày hết hạn")
        print("4. Xuất / Hủy túi máu")
        print("5. Thoát chương trình")
        print("========================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == '1':
            display_inventory(blood_inventory)
        elif choice == '2':
            add_blood_bag(blood_inventory)
        elif choice == '3':
            update_expiry(blood_inventory)
        elif choice == '4':
            remove_blood_bag(blood_inventory)
        elif choice == '5':
            print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
