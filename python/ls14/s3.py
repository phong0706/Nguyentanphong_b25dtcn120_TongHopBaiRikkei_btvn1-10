def validate_score(score_input):
    try:
        score = float(score_input)
        if 0 <= score <= 10:
            return True, score
        return False, None
    except ValueError:
        return False, None

def find_student_by_id(student_list, student_id):
    for index, student in enumerate(student_list):
        if student["student_id"].upper() == student_id.upper():
            return index
    return -1

def get_rank(average_score):
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    return "Yếu"

def display_students(student_list):
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
        return
    for student in student_list:
        print(f"Mã: {student['student_id']} | Tên: {student['name']} | Toán: {student['math_score']} | Anh: {student['english_score']}")

def add_student(student_list):
    while True:
        student_id = input("Nhập Mã Học Viên: ").strip().upper()
        if not student_id:
            print("Mã học viên không được để trống!")
        elif find_student_by_id(student_list, student_id) != -1:
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
        else:
            break
            
    while True:
        name = input("Nhập Tên Học Viên: ").strip().title()
        if not name:
            print("Tên học viên không được để trống!")
        else:
            break
            
    while True:
        math_input = input("Nhập Điểm Toán: ")
        is_valid, math_score = validate_score(math_input)
        if is_valid:
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")
        
    while True:
        english_input = input("Nhập Điểm Anh: ")
        is_valid, english_score = validate_score(english_input)
        if is_valid:
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")
        
    student_list.append({
        "student_id": student_id,
        "name": name,
        "math_score": math_score,
        "english_score": english_score
    })
    print("Thêm học viên thành công!")

def update_score(student_list):
    student_id = input("Nhập mã học viên cần cập nhật: ").strip().upper()
    index = find_student_by_id(student_list, student_id)
    
    if index == -1:
        print(f"Không tìm thấy học viên mang mã {student_id}!")
        return
        
    while True:
        math_input = input("Nhập Điểm Toán mới: ")
        is_valid, math_score = validate_score(math_input)
        if is_valid:
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")
        
    while True:
        english_input = input("Nhập Điểm Anh mới: ")
        is_valid, english_score = validate_score(english_input)
        if is_valid:
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")
        
    student_list[index]["math_score"] = math_score
    student_list[index]["english_score"] = english_score
    print("Cập nhật điểm thi thành công!")

def evaluate_students(student_list):
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
        return
    for student in student_list:
        avg = (student["math_score"] + student["english_score"]) / 2
        rank = get_rank(avg)
        print(f"Mã: {student['student_id']} | Tên: {student['name']} | ĐTB: {avg:.2f} | Xếp loại: {rank}")

def main():
    students = [
        {"student_id": "RA001", "name": "Nguyễn Văn A", "math_score": 8.5, "english_score": 7.0},
        {"student_id": "RA002", "name": "Trần Thị B", "math_score": 9.0, "english_score": 9.5}
    ]
    
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
        print("1. Hiển thị danh sách học viên")
        print("2. Thêm học viên mới")
        print("3. Cập nhật điểm thi theo mã học viên")
        print("4. Đánh giá học lực của toàn bộ học viên")
        print("5. Thoát chương trình")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        match choice:
            case '1':
                display_students(students)
            case '2':
                add_student(students)
            case '3':
                update_score(students)
            case '4':
                evaluate_students(students)
            case '5':
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")



# Phân tích Input/Output cho từng hàm
# Để đập bỏ cấu trúc "spaghetti code" cũ, hệ thống sẽ được chia thành các hàm nhỏ, mỗi hàm đảm nhiệm duy nhất một chức năng:

# validate_score(score_input) (Hàm phụ trợ)

# Input: Chuỗi người dùng nhập vào (string).

# Output: Trả về một tuple gồm (Hợp lệ hay không (bool), Giá trị điểm (float) hoặc None).

# find_student_by_id(student_list, student_id) (Hàm phụ trợ)

# Input: Danh sách học viên (list) và Mã học viên cần tìm (string).

# Output: Vị trí (index) của học viên trong list (int). Trả về -1 nếu không thấy.

# get_rank(average_score) (Hàm phụ trợ)

# Input: Điểm trung bình (float).

# Output: Chuỗi xếp loại học lực (string).

# display_students(student_list)

# Input: Danh sách học viên.

# Output: In danh sách ra màn hình (không có return).

# add_student(student_list)

# Input: Danh sách học viên hiện tại.

# Output: Cập nhật trực tiếp vào danh sách. Sử dụng vòng lặp while kết hợp với validate_score và find_student_by_id để ép người dùng nhập đúng định dạng mới cho qua.

# update_score(student_list)

# Input: Danh sách học viên.

# Output: Cập nhật điểm vào list.

# evaluate_students(student_list)

# Input: Danh sách học viên.

# Output: Tính ĐTB, gọi hàm get_rank và in danh sách kèm xếp loại.

# 2. Tại sao chia nhỏ hàm lại tốt hơn?

# Dễ bắt lỗi (Debug): Nếu chức năng "Cập nhật điểm" bị lỗi, bạn chỉ cần mở đúng hàm update_score ra sửa, không phải mờ mắt dò tìm trong hàng trăm dòng code của vòng lặp while.

# Tái sử dụng (Reusability): Logic kiểm tra điểm hợp lệ (từ 0-10) được dùng ở cả phần "Thêm mới" và "Cập nhật điểm". Thay vì viết lại đoạn code check lỗi 2 lần, ta chỉ cần gọi hàm validate_score là xong.