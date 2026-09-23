def validate_gender(gender_input):
    gender_clean = gender_input.strip().lower()
    if gender_clean in ["nam", "nu"]:
        return True
    return False

def find_patient_index(patient_list, patient_id):
    patient_id_clean = patient_id.strip().upper()
    for i in range(len(patient_list)):
        if patient_list[i][0] == patient_id_clean:
            return i
    return -1

def display_patients(patient_list):
    if not patient_list:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return
    print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    for i in range(len(patient_list)):
        p = patient_list[i]
        print(f"{i+1}. Mã: {p[0]} | Tên: {p[1]} | Giới tính: {p[2]} | Bệnh: {p[3]}")

def add_patient(patient_list):
    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    p_id = input("Nhập mã bệnh nhân: ").strip().upper()
    if not p_id:
        print("Mã bệnh nhân không được để trống!")
        return
    if find_patient_index(patient_list, p_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    p_name = input("Nhập tên bệnh nhân: ").strip().title()
    if not p_name:
        print("Tên bệnh nhân không được để trống!")
        return

    while True:
        p_gender = input("Nhập giới tính Nam/Nu: ")
        if validate_gender(p_gender):
            p_gender = p_gender.strip().title()
            break
        else:
            print("Giới tính không hợp lệ, vui lòng nhập lại!")

    p_disease = input("Nhập chẩn đoán bệnh: ").strip().capitalize()
    
    patient_list.append([p_id, p_name, p_gender, p_disease])
    print("Tiếp nhận bệnh nhân thành công!")

def update_diagnosis(patient_list):
    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    p_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
    if not p_id:
        print("Mã bệnh nhân không được để trống!")
        return
    
    idx = find_patient_index(patient_list, p_id)
    if idx == -1:
        print(f"Không tìm thấy hồ sơ mang mã {p_id}!")
        return
    
    print(f"Tìm thấy bệnh nhân: {patient_list[idx][1]}")
    print(f"Chẩn đoán hiện tại: {patient_list[idx][3]}")
    
    new_disease = input("Nhập chẩn đoán mới: ").strip().capitalize()
    if not new_disease:
        print("Chẩn đoán bệnh không được để trống!")
        return
        
    patient_list[idx][3] = new_disease
    print("Cập nhật chẩn đoán bệnh thành công!")

def search_by_disease(patient_list):
    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    keyword = input("Nhập từ khóa tên bệnh: ").strip().lower()
    if not keyword:
        print("Từ khóa tìm kiếm không được để trống!")
        return
        
    count = 0
    results = []
    for p in patient_list:
        if keyword in p[3].lower():
            results.append(p)
            count += 1
            
    if count > 0:
        print("Kết quả tìm kiếm:")
        for i in range(len(results)):
            p = results[i]
            print(f"{i+1}. Mã: {p[0]} | Tên: {p[1]} | Giới tính: {p[2]} | Bệnh: {p[3]}")
    else:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
        
    print(f"\nCó tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")

def main():
    patients = [
        ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
        ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
    ]
    
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
        print("1. Hiển thị danh sách bệnh nhân")
        print("2. Tiếp nhận bệnh nhân mới")
        print("3. Cập nhật chẩn đoán bệnh theo mã BN")
        print("4. Tìm kiếm và thống kê theo tên bệnh")
        print("5. Thoát chương trình")
        print("===========================================")
        choice = input("Nhập lựa chọn của bạn: ").strip()
        
        if choice == '1':
            display_patients(patients)
        elif choice == '2':
            add_patient(patients)
        elif choice == '3':
            update_diagnosis(patients)
        elif choice == '4':
            search_by_disease(patients)
        elif choice == '5':
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

# \
# 1. Phân tích Input/Output cho từng hàmĐể hệ thống hoạt động trơn tru và chia nhỏ được theo module, 
# mỗi hàm cần có đầu vào (Input) và đầu ra (Output) được định nghĩa rõ ràng:Các hàm phụ trợ (Helper Functions):validate_gender(gender_input)
# Input: Nhận vào 1 tham số là gender_input kiểu dữ liệu String (Chuỗi).Output: Trả về kiểu dữ liệu Boolean (True nếu người dùng nhập đúng định dạng "nam" hoặc "nu", ngược lại trả về False).find_patient_index(patient_list, patient_id)Input: 
# Nhận vào 2 tham số: patient_list kiểu List (Mảng danh sách bệnh nhân hiện tại) và patient_id kiểu String (Mã bệnh nhân cần tìm).Output: Trả về kiểu dữ liệu Integer (Số nguyên). Nếu tìm thấy, trả về vị trí (index) của bệnh nhân đó trong mảng (từ $0$ trở đi). Nếu không tìm thấy, trả về -1.Các hàm nghiệp vụ chính:display_patients(patient_list), 
# add_patient(patient_list), update_diagnosis(patient_list), search_by_disease(patient_list)Input: Nhận vào tham số patient_list kiểu List (Mảng chứa danh sách bệnh nhân).