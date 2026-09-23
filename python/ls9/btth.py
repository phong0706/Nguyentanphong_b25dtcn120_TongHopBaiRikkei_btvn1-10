branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False]

while True:
    print("===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
    print("4. Thoát chương trình")
    print("================================================")
    
    choice = int(input("Nhập lựa chọn của bạn (1-4): "))
    
    match choice:
        case 1:
            print("-" * 55)
            for i, branch_name in enumerate(branch_names):
                status = "Đạt" if target_achieved[i] else "Không Đạt"
                print(f"{branch_name:<25} | {daily_revenues[i]:>12} VNĐ | {status}")
            print("-" * 55)
            print(f"TỔNG DOANH THU HỆ THỐNG: {sum(daily_revenues)} VNĐ\n")
        case 2:
            max_revenue = max(daily_revenues)
            min_revenue = min(daily_revenues)
            
            max_index = daily_revenues.index(max_revenue)
            min_index = daily_revenues.index(min_revenue)
            
            print(f"Chi nhánh cao nhất: {branch_names[max_index]} với {max_revenue} VNĐ")
            print(f"Chi nhánh thấp nhất: {branch_names[min_index]} với {min_revenue} VNĐ\n")  
        case 3:
            failed_branches = []
            for i, is_achieved in enumerate(target_achieved):
                if not is_achieved:
                    failed_branches.append(branch_names[i])
            print('Danh sách cơ sở không đạt chỉ tiêu')
            print(failed_branches)
        case 4:
            print('Hệ thống ghi lại dữ liệu hoàn tất. Tạm biệt !')
            break
        case _:
            print('Lựa chọn không hợp lệ !')