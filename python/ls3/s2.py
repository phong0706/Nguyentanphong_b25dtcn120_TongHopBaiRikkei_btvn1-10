print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")

for employee_number in range(1, 4):
    print("--- Đang xử lý nhân viên số", employee_number, "---")
    
    working_days = int(input("Nhập số ngày công trong tháng: "))
    
    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
        print("--------------------------------------------------\n")
        continue
        
    bonus_amount = working_days * 200000
    print("-> Đã gửi Email: Chúc mừng nhận được", bonus_amount, "VNĐ tiền thưởng!")
    print("--------------------------------------------------\n")

print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")

#Lỗi: 
# Trong đoạn mã cũ của bạn, lệnh if chỉ làm đúng một việc là in ra màn hình dòng chữ "CẢNH BÁO". 
# Tuy nhiên, sau khi in xong, nó không có cơ chế nào để ngăn chặn chương trình chạy tiếp. Do đó, mã vẫn trôi tuột xuống dưới, 
# lấy $0 \times 200000 = 0$ và gửi email như bình thường.

# fix:
# Từ khóa continue được sinh ra để xử lý tình huống này. continue có nghĩa là: "Bỏ qua toàn bộ các câu lệnh còn lại ở phía dưới, 
# và quay ngược lên đầu để bắt đầu vòng lặp tiếp theo ngay lập tức".