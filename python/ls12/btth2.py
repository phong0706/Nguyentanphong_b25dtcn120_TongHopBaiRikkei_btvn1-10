saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    print('\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====')
    print('1. Xem danh sách sổ tiết kiệm')
    print('2. Mở số tiết kiêm mới')
    print('3. Cập nhật thông tin số tiết kiệm')
    print('4. Tất toán hoặc xóa sổ tiết kiệm')
    print('5. Tính lãi dự kiến khi đến hạn')
    print('6. Kiểm tra điều kiện rút trước hạn')
    print('7. Thoát chương trình')
    print('==========================================================')
    
    try:
        choice = int(input('Mời bạn nhập lựa chọn: '))
    except ValueError:
        print('Vui lòng nhập lại (chỉ nhập số): ')
        continue
        
    match choice:
        case 1:
            if len(saving_accounts) == 0:
                print('Danh sách tài khoản đang trống!')
            else:
                print('Danh sách sản phẩm hiện tại:')
                for index, accounts in enumerate(saving_accounts, start=1):
                    accounts_id = accounts['account_id']
                    accounts_name = accounts['customer_name']
                    accounts_balance = accounts['balance']
                    accounts_month = accounts['term_months'] 
                    accounts_rate = accounts['interest_rate']
                    accounts_status = accounts['status']
                    
                    print(f"{index:<4} | {accounts_id:<6} | Khách hàng: {accounts_name:<15} | Số tiền gửi: {accounts_balance:12.0f}đ | Kỳ hạn: {accounts_month:<2} tháng | Lãi suất: {accounts_rate:<4}%/năm | Trạng thái: {accounts_status:<8}")
                    
        case 2:
            accounts_id = input('Nhập mã sổ tiết kiệm: ').strip().upper()
            exit_account = None
            
            for accounts in saving_accounts:
                if accounts['account_id'] == accounts_id:
                    exit_account = accounts
                    break
                    
            if exit_account:
                print('Mã khách hàng đã tồn tại trên hệ thống!')
            else:
                accounts_name = input('Nhập tên khách hàng mới: ').strip().title()
                if not accounts_name:
                    print('Tên khách hàng không được để trống!')
                    continue
                try:
                    accounts_balance = int(input('Nhập số tiền gửi mới: '))
                    accounts_month = int(input('Nhập kỳ hạn theo tháng: '))
                    accounts_rate = float(input('Nhập lãi suất năm: ')) 
                    
                    if accounts_balance <= 0 or accounts_month <= 0 or accounts_rate <= 0:
                        print('Số tiền gửi, kỳ hạn gửi, lãi suất năm phải lớn hơn 0.')
                    else:
                        new_saving_accounts = {
                            'account_id': accounts_id,
                            'customer_name': accounts_name,
                            'balance': accounts_balance,
                            'term_months': accounts_month,
                            'interest_rate': accounts_rate,
                            'status': 'active' 
                        }
                        saving_accounts.append(new_saving_accounts)
                        print('Mở sổ tiết kiệm thành công!')
                except ValueError:
                    print('Lỗi! Vui lòng nhập số hợp lệ.')
                    
        case 3:
            accounts_id = input('Nhập mã số tiết kiệm cần cập nhật: ').strip().upper()
            found = False
            
            for accounts in saving_accounts:
                if accounts['account_id'] == accounts_id:
                    found = True
                    if accounts['status'] != 'active':
                        print('Không thể cập nhật sổ tiết kiệm đã tất toán!')
                        break
                        
                    print(f"Đang cập nhật thông tin sổ tiết kiệm có mã: {accounts['account_id']}")
                    new_account_name = input('Nhập tên khách hàng mới: ').strip().title()
                    
                    if not new_account_name:
                        print('Tên khách hàng không được để trống!')
                        break
                        
                    try:
                        new_accounts_balance = int(input('Nhập số tiền gửi mới: '))
                        new_accounts_year = int(input('Nhập kỳ hạn mới (tháng): '))
                        new_accounts_rate = float(input('Nhập lãi suất năm mới: '))
                        
                        if new_accounts_balance <= 0 or new_accounts_rate <= 0 or new_accounts_year <= 0:
                            print('Số tiền gửi, kỳ hạn và lãi suất phải lớn hơn 0.')
                        else:
                            accounts['customer_name'] = new_account_name
                            accounts['balance'] = new_accounts_balance
                            # Sửa lại thành term_months cho khớp với khai báo ban đầu
                            accounts['term_months'] = new_accounts_year 
                            accounts['interest_rate'] = new_accounts_rate
                            print('Cập nhật sổ tiết kiệm thành công!')
                    except ValueError:
                        print('Lỗi! Phải nhập số hợp lệ cho tiền, kỳ hạn và lãi suất.')
                    break
                    
            if not found:
                print('Không tìm thấy mã sổ tiết kiệm!')
                
        case 4:
            accounts_id = input('Nhập mã sổ tiết kiệm cần tất toán/xóa: ').strip().upper()
            found = False
            for accounts in saving_accounts:
                if accounts['account_id'] == accounts_id:
                    found = True
                    if accounts['status'] == 'closed':
                        print('Sổ này đã được tất toán từ trước!')
                    else:
                        accounts['status'] = 'closed'
                        print(f"Đã tất toán thành công sổ tiết kiệm {accounts_id}.")
                    break
            if not found:
                print('Không tìm thấy mã sổ tiết kiệm!')
                
        case 5:
            accounts_id = input('Nhập mã sổ tiết kiệm cần tính lãi: ').strip().upper()
            found = False
            for accounts in saving_accounts:
                if accounts['account_id'] == accounts_id:
                    found = True
                    if accounts['status'] != 'active':
                        print('Chỉ tính lãi cho sổ đang hoạt động (active)!')
                    else:
                        tien_lai = accounts['balance'] * (accounts['interest_rate'] / 100) * (accounts['term_months'] / 12)
                        tong_tien = accounts['balance'] + tien_lai
                        print(f"Tiền lãi dự kiến: {tien_lai:,.0f} đ")
                        print(f"Tổng tiền nhận khi đến hạn: {tong_tien:,.0f} đ")
                    break
            if not found:
                print('Không tìm thấy mã sổ tiết kiệm!')
                
        case 6:
            accounts_id = input('Nhập mã sổ tiết kiệm cần kiểm tra: ').strip().upper()
            found = False
            for accounts in saving_accounts:
                if accounts['account_id'] == accounts_id:
                    found = True
                    if accounts['status'] != 'active':
                        print('Chỉ kiểm tra cho sổ đang hoạt động (active)!')
                        break
                    
                    try:
                        so_thang_thuc_gui = int(input('Nhập số tháng thực gửi: '))
                        if so_thang_thuc_gui <= 0:
                            print('Số tháng thực gửi phải là số nguyên dương.')
                            break
                            
                        # Nếu rút trước hạn
                        if so_thang_thuc_gui < accounts['term_months']:
                            lai_suat_ap_dung = 0.5
                            print('Khách hàng rút trước hạn. Áp dụng lãi suất 0.5%/năm.')
                        # Nếu đủ hạn hoặc lố hạn
                        else:
                            lai_suat_ap_dung = accounts['interest_rate']
                            print(f"Khách hàng gửi đủ kỳ hạn. Áp dụng lãi suất {lai_suat_ap_dung}%/năm.")
                            
                        tien_lai_thuc_nhan = accounts['balance'] * (lai_suat_ap_dung / 100) * (so_thang_thuc_gui / 12)
                        tong_tien_thuc_nhan = accounts['balance'] + tien_lai_thuc_nhan
                        
                        print(f"Tiền lãi thực nhận: {tien_lai_thuc_nhan:,.0f} đ")
                        print(f"Tổng tiền thực nhận: {tong_tien_thuc_nhan:,.0f} đ")
                        
                    except ValueError:
                        print('Lỗi! Số tháng thực gửi phải là số.')
                    break
            if not found:
                print('Không tìm thấy mã sổ tiết kiệm!')
                
        case 7:
            print('Cảm ơn bạn đã sử dụng hệ thống! Tạm biệt.')
            break
            
        case _:
            print('Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 7.')