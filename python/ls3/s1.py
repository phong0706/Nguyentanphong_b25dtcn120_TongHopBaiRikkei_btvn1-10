print("--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")

total_budget = 0

for employee_number in range(1, 4):
    print("Đang xử lý nhân viên số", employee_number)
    salary = int(input("  Nhập mức lương (VNĐ): "))
    total_budget = total_budget + salary

print("=> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VNĐ")

#Trong đoạn mã cũ, biến total_budget = 0 bị đặt bên trong vòng lặp for. Khối lệnh này có nghĩa là mỗi khi 
# chuyển sang tính lương cho nhân viên tiếp theo, 
# chương trình lại tự động khởi tạo lại biến về giá trị 0 rồi mới thực hiện phép cộng. Hậu quả là số tiền bị xóa đi làm lại 
# ở mỗi vòng lặp, và tổng tiền cuối cùng in ra màn hình chỉ là mức lương của người cuối cùng (nhân viên số 3).

# Đưa lệnh total_budget = 0 ra hẳn bên ngoài và nằm trước vòng lặp. Như vậy, chương trình chỉ tạo một bộ nhớ lưu trữ duy nhất ngay từ đầu, 
# sau đó liên tục cộng dồn thêm mức lương mới vào qua mỗi vòng lặp để ra được tổng chính xác