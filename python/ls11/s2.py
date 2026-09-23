# Dưới đây là phần phân tích chi tiết các lỗi trong logic xử lý dictionary để bạn có thể nắm rõ vấn đề:

# Phân tích lỗi
# Dictionary employee gồm những key nào?
# Dictionary này gồm 4 key ban đầu: "employee_id", "full_name", "department", và "status".

# Vì sao dòng employee_id = employee[0] gây lỗi?
# Vì dictionary lấy dữ liệu thông qua key, không phải qua vị trí index. Key 0 không tồn tại trong dictionary này nên chương trình báo lỗi KeyError.

# Dictionary có truy cập phần tử bằng index giống list không?
# Không. Dictionary là cấu trúc dữ liệu lưu trữ theo cặp key - value, không có thứ tự index bắt đầu từ 0 giống như list.

# Muốn lấy mã nhân viên "NV001", cần viết lệnh như thế nào?
# Cần dùng lệnh: employee["employee_id"]

# Vì sao dòng full_name = employee["name"] gây lỗi?
# Vì key "name" không tồn tại trong dictionary ban đầu, việc cố gắng truy cập một key không có sẵn sẽ dẫn đến lỗi KeyError.

# Key đúng để lấy họ tên nhân viên là gì?
# Key đúng là "full_name".

# Vì sao dòng employee["employee_status"] = "official" chưa cập nhật đúng trạng thái nhân viên?
# Lệnh này không ghi đè lên trạng thái cũ mà lại tạo ra một cặp key - value hoàn toàn mới (do key "employee_status" chưa từng tồn tại), khiến thông tin bị dư thừa và trạng thái cũ ở key "status" vẫn giữ nguyên là "probation".

# Muốn cập nhật trạng thái nhân viên, cần dùng key nào?
# Cần dùng đúng key gốc là "status".

# Vì sao dòng employee.append("base_salary", 15000000) gây lỗi?
# Vì phương thức .append() chỉ được sử dụng để thêm phần tử vào kiểu dữ liệu danh sách (list), không áp dụng được cho dictionary.

# Dictionary có phương thức append() không?
# Không.

# Muốn thêm lương cơ bản base_salary bằng 15000000, cần viết lệnh như thế nào?
# Cần gán giá trị trực tiếp cho key mới: employee["base_salary"] = 15000000

# Vì sao dòng del employee["team"] gây lỗi?
# Vì key "team" không tồn tại trong dictionary. Lệnh del hoặc pop() sẽ báo lỗi nếu bạn cố gắng xóa một key không có thực.

# Muốn xóa thông tin phòng ban, cần dùng key nào?
# Cần dùng key "department".

employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

employee_id = employee["employee_id"]

full_name = employee["full_name"]

employee["status"] = "official"

employee["base_salary"] = 15000000

del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)