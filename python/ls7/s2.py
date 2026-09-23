transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid   "

transaction = transaction.strip()
parts = transaction.split("|")

student_name = parts[0].strip().title()
course_code = parts[1].strip()
amount = int(parts[2].strip())
amount_formatted = f"{amount:,}"
status = parts[3].strip().upper()

print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", amount_formatted, "VND")
print("Trạng thái:", status)

# String là Immutable (Bất biến): Gọi transaction.strip() hệ thống chỉ tạo ra một bản sao mới ở ô nhớ khác. 
# Phải dùng phép gán (transaction = ...) để đè lên biến cũ, nếu không chuỗi gốc không thay đổi.

# Ký tự phân tách (Delimiter): Dữ liệu thực tế đang dùng dấu gạch dọc |.

# Tại sao split("-") sai logic: Hệ thống sẽ đi tìm dấu - (chỉ xuất hiện 1 lần ở PYTHON-01) 
# để băm chuỗi, hoàn toàn sai với cấu trúc ngăn cách dữ liệu ban đầu.

# Hậu quả băm sai: Vì chỉ có một dấu -, mảng parts cắt ra chỉ có 2 phần tử (index 0 và 1). 
# Các dòng code dưới cố truy xuất parts[2] và parts[3] sẽ gây lỗi IndexError: list index out of range và sập chương trình ngay.

# Tại sao cần .strip() lại từng phần: Sau khi split("|"), các phần tử vẫn bị dính khoảng trắng thừa (VD: " nguyEN vAn a "). 
# Nếu không dọn sạch bằng .strip(), hàm .title() sẽ in hoa cái "khoảng trắng" đầu tiên thay vì chữ "n".

# Ép kiểu (Type Casting) trước khi format tiền: Hàm .split() luôn trả về các String (chuỗi). Cú pháp định dạng phẩy hàng nghìn f"{amount:,}" 
# chỉ hỗ trợ kiểu Number (Int/Float). Bắt buộc phải dùng int() ép từ chuỗi sang số nguyên thì mới format được.