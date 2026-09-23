print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")

for employee_number in range(1, 4):
    print("--- Đang xử lý nhân viên số", employee_number, "---")

    working_days = int(input("Nhập số ngày công trong tháng: "))

    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
        print("-----------------------------------------\n")
        continue

    bonus_amount = working_days * 200000
    print("-> Đã gửi Email: Chúc mừng nhận được", bonus_amount, "VNĐ tiền thưởng!")
    print("-----------------------------------------\n")

print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")

# Phân tích lỗi:
# Bản chất vấn đề: Máy tính luôn đọc code tuột từ trên xuống dưới. 
# Câu lệnh if cũ chỉ làm mỗi một việc là in ra câu cảnh báo, xong rồi nó vẫn tiếp tục chạy các dòng tính tiền 
# và gửi email ở bên dưới vì không có ai bảo nó phải dừng lại.Hậu quả: Nhập 0 ngày In cảnh báo Vẫn thản nhiên 
# lấy 0 nhân với 200.000  Gửi email "chúc mừng 0 VNĐ".

# Cách giải quyết: Đặt thêm lệnh continue ngay bên dưới câu cảnh báo. 
# Lệnh này đóng vai trò như một biển báo "Quay đầu, bỏ qua hết phần dưới đi!" – giúp hệ thống lập tức ngắt việc tính thưởng và chuyển sang 
# xử lý nhân viên tiếp theo.