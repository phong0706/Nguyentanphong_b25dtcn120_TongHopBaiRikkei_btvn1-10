# Phân tích Input/Output
# Input:

# patient_name (String): Dữ liệu nguyên thủy nhập từ bàn phím, cần kiểm tra khoảng trắng.

# age (Integer): Dữ liệu nhập vào cần được ép kiểu sang số nguyên.

# Output:

# Trường hợp dữ liệu đúng: In ra Phiếu khám bệnh gồm patient_name, age và thông báo luồng khám tương ứng.

# Trường hợp dữ liệu rơi vào bẫy: In ra thông báo lỗi và ngắt chương trình hoàn toàn, không có phiếu nào được tạo ra.

# Xử lý Bẫy 1: Sử dụng các hàm xử lý chuỗi có sẵn của ngôn ngữ lập trình để kiểm tra độ dài chuỗi và loại bỏ các khoảng trắng thừa. 
# Nếu sau khi loại bỏ khoảng trắng mà chuỗi rỗng, kích hoạt lỗi.

# Xử lý Bẫy 2: Sử dụng toán tử logic OR để kiểm tra điều kiện ngoại lệ của age. Nếu age < 0 hoặc age > 150, kích hoạt lỗi.

# Phân luồng: Khi dữ liệu đã vượt qua các chốt kiểm tra an toàn, sử dụng cấu trúc if-elif-else tuần tự từ thấp lên cao 
# (hoặc từ cao xuống thấp) để xác định luồng khám.

import sys

patient_name = input("Nhập họ và tên bệnh nhân: ").strip()

if patient_name == "":
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
    sys.exit()

try:
    age = int(input("Nhập tuổi của bệnh nhân: "))
except ValueError:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
    sys.exit()

if age < 0 or age > 150:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
    sys.exit()

if age < 6:
    triage_result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
elif age >= 80:
    triage_result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
else:
    triage_result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

print("\n--- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---")
print(f"Họ và tên: {patient_name}")
print(f"Tuổi: {age}")
print(f"Kết quả phân luồng: {triage_result}")