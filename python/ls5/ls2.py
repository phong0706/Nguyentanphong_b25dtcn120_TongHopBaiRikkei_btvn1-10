branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

total_students = 0

for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}")
    
    for classroom in range(1, class_count + 1):
        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
        total_students += student_count
        
    print(f"Chi nhánh {branch}: {total_students} học viên")

# Lỗi này là do vị trí khởi tạo biến total_students đang bị vứt ở tít bên ngoài vòng lặp chi nhánh. Mình trace code cụ thể ra sẽ thấy ngay nguyên nhân:

# Vì sao Chi nhánh 1 đúng là 83: Lúc bắt đầu chạy, biến total_students bằng 0. Chương trình cộng dồn số học viên 3 lớp của chi nhánh này (30 + 25 + 28) thì ra chuẩn 83.

# Vì sao Chi nhánh 2 nhảy lên 143: Vấn đề bắt đầu ở đây. Khi chạy xong chi nhánh 1, biến total_students không được reset về 0 mà vẫn đang ôm con số 83. Xong nó cộng tiếp 3 lớp của chi nhánh 2 vào (20 + 22 + 18 = 60). Máy tính lấy luôn 83 + 60 = 143.

# Vì sao Chi nhánh 3 vọt lên 240: Lặp lại y xì cái lỗi trên. Biến tổng lúc này đang là 143, đem cộng thêm 97 học viên thực tế của chi nhánh 3 (35 + 32 + 30) thì nó lên thẳng 143 + 97 = 240.