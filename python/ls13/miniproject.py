parking_lot = []
next_id = 1

def input_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Lỗi: Dữ liệu không hợp lệ. Vui lòng nhập số nguyên!")

while True:
    print("\n" + "="*55)
    print("           QUẢN LÝ BÃI XE - SMART PARKING           ")
    print("="*55)
    print("  1. Check-in (Đăng ký xe vào)")
    print("  2. Báo cáo tồn kho (Hiển thị danh sách)")
    print("  3. Tìm kiếm xe (Theo biển số)")
    print("  4. Check-out (Xử lý xe ra & Tính phí)")
    print("  5. Thoát chương trình")
    print("="*55)
    
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
    if choice == '1':
        print("\n--- CHECK-IN ---")
        
        while True:
            plate = input("Nhập biển số xe: ").strip()
            if not plate:
                print("Lỗi: Biển số không được để trống!")
                continue
            
            is_duplicate = False
            for car in parking_lot:
                if car['plate'] == plate:
                    is_duplicate = True
                    break
                    
            if is_duplicate:
                print("Lỗi: Biển số xe đã tồn tại trong bãi!")
            else:
                break
                
        while True:
            v_type = input_int("Nhập loại xe (1: Xe máy, 2: Ô tô): ")
            if v_type in [1, 2]:
                break
            print("Lỗi: Chỉ được nhập 1 (Xe máy) hoặc 2 (Ô tô)!")
            
        entry_time = input_int("Nhập giờ vào (số nguyên, ví dụ: 7, 8, 14): ")
        
        new_car = {
            'id': next_id,
            'plate': plate,
            'type': 'Xe máy' if v_type == 1 else 'Ô tô',
            'entry_time': entry_time,
            'rate': 5000 if v_type == 1 else 10000
        }
        parking_lot.append(new_car)
        print(f" Thành công! Đã ghi nhận xe {plate} với ID {next_id}.")
        next_id += 1

    elif choice == '2':
        print("\n--- BÁO CÁO TỒN KHO ---")
        if len(parking_lot) == 0:
            print("ERR-02: Bãi xe hiện đang trống, không có dữ liệu.")
        else:
            print(f"{'ID':<5} | {'Biển số':<15} | {'Loại xe':<10} | {'Giờ vào':<10} Hours")
            print("-" * 50)
            for car in parking_lot:
                print(f"{car['id']:<5} | {car['plate']:<15} | {car['type']:<10} | {car['entry_time']:<10}")

    elif choice == '3':
        print("\n--- TÌM KIẾM XE ---")
        search_plate = input("Nhập biển số cần tìm: ").strip()
        
        found_car = None
        for car in parking_lot:
            if car['plate'] == search_plate:
                found_car = car
                break
                
        if found_car:
            print("Đã tìm thấy thông tin xe:")
            print(found_car)
        else:
            print("ERR-04: Không tìm thấy xe có biển số này trong bãi.")

    elif choice == '4':
        print("\n--- CHECK-OUT ---")
        out_plate = input("Nhập biển số xe ra: ").strip()
        
        target_car = None
        for car in parking_lot:
            if car['plate'] == out_plate:
                target_car = car
                break
                
        if not target_car:
            print("ERR-04: Không tìm thấy xe có biển số này trong bãi.")
        else:
            while True:
                exit_time = input_int(f"Nhập giờ ra (Giờ vào đang là {target_car['entry_time']}): ")
                if exit_time >= target_car['entry_time']:
                    break
                print("Lỗi logic: Giờ ra phải lớn hơn hoặc bằng giờ vào! Vui lòng nhập lại.")
            
            hours_parked = exit_time - target_car['entry_time']
            if hours_parked == 0:
                hours_parked = 1
                
            total_fee = hours_parked * target_car['rate']
            
            print(f"Xử lý thành công xe {out_plate}.")
            print(f"Thời gian gửi: {hours_parked} giờ. Tổng phí: {total_fee:,} VNĐ.")
            
            parking_lot.remove(target_car)

    elif choice == '5':
        print("Đang thoát chương trình. Hẹn gặp lại!")
        break

    else:
        print("Lựa chọn không hợp lệ. Vui lòng chỉ nhập từ 1 đến 5.")