raw_logs = []
processed_logs = []

def nhap_va_lam_sach():
    global raw_logs
    print("--- NẠP DỮ LIỆU LOG ---")
    log_input = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
    
    bang_xoa = str.maketrans('', '', '!@#$')
    log_sach = log_input.translate(bang_xoa)
    
    raw_logs = [log.strip() for log in log_sach.split(';') if log.strip()]
    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")

def loc_canh_bao():
    global processed_logs
    
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        return

    processed_logs = [
        log for log in raw_logs 
        if "error" in log.lower() or "critical" in log.lower()
    ]
    
    print("--- LỌC CẢNH BÁO ---")
    print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
    for log in processed_logs:
        print(f"- {log}")

def ma_hoa_ip():
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        return []
    
    if not processed_logs:
        print("Không có cảnh báo nguy hiểm nào để mã hóa.")
        return []

    masked_logs = []
    
    for log in processed_logs:
        tu_don = log.split()
        log_an_toan = log
        
        for tu in tu_don:
            if '.' in tu:
                phan_tu = tu.split('.')
                if len(phan_tu) == 4:
                    ip_moi = f"{phan_tu[0]}.{phan_tu[1]}.*.*"
                    log_an_toan = log_an_toan.replace(tu, ip_moi)
                    
        masked_logs.append(log_an_toan)

    print("--- MÃ HÓA IP ---")
    print("Báo cáo log an toàn:")
    for i, log in enumerate(masked_logs, 1):
        print(f"{i}. {log}")
        
    return masked_logs

def main():
    while True:
        print("\n============= SECURITY LOG ANALYZER =============")
        print("1. Nhập và làm sạch dữ liệu Log thô")
        print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
        print("3. Mã hóa địa chỉ IP (Masking)")
        print("4. Đóng hệ thống")
        print("=================================================")
        
        lua_chon = input("Chọn chức năng (1-4): ")
        
        if lua_chon == '1':
            nhap_va_lam_sach()
        elif lua_chon == '2':
            loc_canh_bao()
        elif lua_chon == '3':
            ma_hoa_ip()
        elif lua_chon == '4':
            print("Đóng hệ thống thành công. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")