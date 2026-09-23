patient_diagnoses = ["Sốt Xuất Huyết"]

# Hàm chuẩn hóa tên bệnh và thêm vào hồ sơ
def add_diagnosis(raw_diagnosis, current_list):
    # Bước 1: Chuẩn hóa chuỗi và gán lại giá trị để không bị mất
    # Cắt khoảng trắng 2 đầu bằng strip(), sau đó viết hoa chữ cái đầu bằng title()
    chuoi_chuan_hoa = raw_diagnosis.strip().title()
    
    # Bước 2: Dùng append() để thêm nguyên vẹn cả cụm từ vào danh sách bệnh án
    current_list.append(chuoi_chuan_hoa)
    
    return current_list

# Bác sĩ nhập thêm một chẩn đoán mới bị lỗi định dạng
new_diagnosis = "  viEm phE QUan  "

# Gọi hàm để xử lý và cập nhật hồ sơ
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)

# 1. Phân tích lỗi (Trả lời 4 câu hỏi yêu cầu)
# Tại sao strip() và title() không làm thay đổi biến raw_diagnosis?

# Trong Python, chuỗi (String) là kiểu dữ liệu bất biến (immutable). Nghĩa là một khi đã tạo ra, bạn không thể thay đổi giá trị gốc của nó. Các hàm như strip() hay title() không sửa trực tiếp trên chuỗi cũ mà sẽ sinh ra một chuỗi mới. Vì đoạn code cũ không lưu lại chuỗi mới này nên giá trị ban đầu vẫn giữ nguyên.

# Cần sửa cú pháp gán biến như thế nào?

# Bạn cần gán kết quả trả về từ các hàm đó vào lại chính biến cũ (hoặc một biến mới) để lưu trữ. Cú pháp đúng là: raw_diagnosis = raw_diagnosis.strip().title()

# extend() hoạt động ra sao và tại sao chữ cái bị "vỡ vụn"?

# Hàm extend() được thiết kế để nhận vào một tập hợp (iterable) và lấy từng phần tử bên trong tập hợp đó ném vào list. Khi bạn truyền một chuỗi (String) vào extend(), Python coi chuỗi đó là một tập hợp các ký tự rời rạc, dẫn đến việc nó bóc tách từng chữ cái 'v', 'i', 'E', 'm' và dấu cách để đưa vào danh sách bệnh án.

# Thay thế bằng phương thức nào?

# Để thêm nguyên vẹn một đối tượng (ở đây là nguyên cả một cụm từ) vào cuối list, bạn cần sử dụng hàm append().