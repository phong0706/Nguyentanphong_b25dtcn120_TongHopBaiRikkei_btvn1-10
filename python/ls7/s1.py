student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name = student_name.strip()
student_name = student_name.title()

student_code = student_code.strip()
student_code = student_code.upper()

email = email.strip()
email = email.lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)

# # Gốc rễ vấn đề: Do String trong Python là kiểu dữ liệu Immutable (bất biến). Bạn không thể thay đổi giá trị của chuỗi tại ô nhớ ban đầu.

# Tại sao gọi hàm không tác dụng: Khi gọi các phương thức .strip(), .title(), .upper(), .lower(), hệ thống không sửa chuỗi gốc mà cấp phát một 
# ô nhớ mới, tạo ra một bản sao đã xử lý và trả về (return) bản sao đó. Biến cũ vẫn trỏ về ô nhớ cũ.

# Cách để có hiệu lực: Bắt buộc phải gán lại (reassign) kết quả mới đó đè lên biến cũ bằng toán tử =