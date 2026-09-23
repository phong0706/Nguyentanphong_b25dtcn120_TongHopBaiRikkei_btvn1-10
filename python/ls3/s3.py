print("--- KIOSK NHẬP LIỆU NHÂN SỰ SỐ TECHCORP ---")

for index in range(1, 4):
    print(f"\n--- Nhập liệu cho nhân sự số {index} ---")
    
    emp_id = input("Mã nhân viên: ")
    full_name = input("Họ và tên: ")
    department = input("Phòng ban công tác: ")
    
    if not emp_id.strip() or not full_name.strip():
        print("CẢNH BÁO: Mã nhân viên và Họ tên không được bỏ trống hoặc chỉ chứa khoảng trắng. Hủy tạo hồ sơ!")
        continue
        
    print("\n========================================")
    print("         PHIẾU HỒ SƠ ĐIỆN TỬ")
    print("========================================")
    print(f"Mã nhân viên : {emp_id.strip().upper()}")
    print(f"Họ và tên    : {full_name.strip().title()}")
    print(f"Phòng ban    : {department.strip()}")
    print("========================================")

print("\nĐã hoàn thành thủ tục onboarding cho 3 nhân sự. Hệ thống đóng.")

# Lỗi strip()
# Nếu người dùng chỉ nhập toàn dấu cách input = "   ", strip() sẽ biến nó thành chuỗi rỗng "".

# Nếu người dùng bấm Enter ngay mà không nhập gì, nó vốn đã là chuỗi rỗng ""

# Toán tử not và or: Cấu trúc if not emp_id.strip() or not full_name.strip(): mang ý nghĩa: Nếu sau khi dọn dẹp khoảng trắng mà mã nhân viên bị rỗng, HOẶC họ tên bị rỗng, thì ngay lập tức kích hoạt lỗi.

# Lệnh continue: Tương tự như bài toán gửi email thưởng tết, khi phát hiện dữ liệu rác, continue sẽ ngắt ngang vòng lặp hiện tại. Chương trình bỏ qua toàn bộ phần in Phiếu Hồ sơ ở bên dưới và chuyển sang hỏi thông tin của người tiếp theo.