import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def show_devices(devices):
    if not devices:
        print("\n[Hệ thống trống]")
        return
    print(f"\n{'ID':<10} | {'Location':<20} | {'Old':<10} | {'New':<10} | {'Status':<10}")
    for d in devices:
        print(f"{d['id']:<10} | {d['location']:<20} | {d['old_index']:<10} | {d['new_index']:<10} | {d['status']:<10}")

def update_indices(devices):
    device_id = input("Nhập mã thiết bị: ")
    device = next((d for d in devices if d['id'] == device_id), None)
    
    if not device:
        print("ERR-E01: Không tìm thấy thiết bị.")
        return

    while True:
        try:
            new_idx = int(input("Nhập chỉ số mới: "))
            if new_idx >= device['old_index']:
                device['new_index'] = new_idx
                print("Cập nhật thành công!")
                break
            else:
                print("ERR-E02: Chỉ số mới không được nhỏ hơn chỉ số cũ.")
        except ValueError:
            print("Lỗi: Vui lòng nhập số nguyên.")

def activate_alarm(devices):
    device_id = input("Nhập mã thiết bị cần duyệt cảnh báo: ")
    device = next((d for d in devices if d['id'] == device_id), None)
    
    if not device:
        print("ERR-E01: Không tìm thấy thiết bị.")
    elif device['status'] == 'Overload':
        print("[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!")
    elif (device['new_index'] - device['old_index']) > 5000:
        device['status'] = 'Overload'
        logging.warning(f"Thiết bị {device_id} đã vượt ngưỡng tiêu thụ. Chuyển trạng thái sang OVERLOAD!")
        print(f"[Thành công]: Thiết bị {device_id} đã được kích hoạt trạng thái OVERLOAD!")
    else:
        print("Thiết bị đang hoạt động bình thường.")

def calculate_energy_financials(devices):
    total_consumption = sum(d['new_index'] - d['old_index'] for d in devices)
    rate = 3000
    total_cost = total_consumption * rate
    discount_rate = 0
    
    if total_consumption >= 50000:
        discount_rate = 3
        total_cost *= 0.97
        
    return (total_consumption, discount_rate, total_cost)

def main():
    devices = [
        {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},
        {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}
    ]
    
    while True:
        print("\n--- MENU ---")
        print("1. Xem danh sách thiết bị\n2. Cập nhật chỉ số điện\n3. Kích hoạt cảnh báo quá tải\n4. Báo cáo tài chính\n5. Thoát")
        try:
            choice = int(input("Mời chọn chức năng (1-5): "))
            if choice == 1:
                show_devices(devices)
            elif choice == 2:
                update_indices(devices)
            elif choice == 3:
                activate_alarm(devices)
            elif choice == 4:
                cons, disc, cost = calculate_energy_financials(devices)
                print(f"\n--- BÁO CÁO TÀI CHÍNH NĂNG LƯỢNG ---")
                print(f"+ Tổng lượng điện tiêu thụ: {cons:,} kWh")
                print(f"+ Tỷ lệ chiết khấu áp dụng: {disc}%")
                print(f"+ Tổng chi phí năng lượng phải trả sau chiết khấu: {cost:,.0f} VND")
            elif choice == 5:
                print("Cảm ơn bạn đã sử dụng phần mềm Smart Energy Monitor!\n[Chương trình kết thúc]")
                break
            else:
                print("Lựa chọn không hợp lệ.")
        except ValueError:
            print("Vui lòng nhập số từ 1-5.")

if __name__ == "__main__":
    main()