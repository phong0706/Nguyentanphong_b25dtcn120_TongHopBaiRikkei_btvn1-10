# (1) Phân tích và thiết kế giải pháp

# Phân tích Input/Output:

# Input: Cần nhập vào 3 biến kiểu số nguyên (int): Tổng số phòng học, Số hàng ghế của từng phòng, Số ghế trên mỗi hàng.

# Output: Sơ đồ chỗ ngồi được vẽ bằng các ký tự * hoặc các dòng thông báo lỗi tương ứng với từng bẫy dữ liệu.

# Đề xuất giải pháp:

# Ngay khi nhập số lượng phòng, dùng if kiểm tra ngay bẫy 1 (<= 0). Nếu dính bẫy thì in thông báo rồi kết thúc luôn, ngược lại thì cho chạy vòng lặp.

# Dùng vòng lặp for bên ngoài để duyệt qua từng phòng học.

# Bên trong vòng lặp phòng, sau khi nhập số hàng và số ghế, kiểm tra bẫy 3 trước (> 10). Nếu dính thì dùng lệnh break để thoát hẳn vòng lặp lớn, dừng mọi việc nhập liệu.

# Tiếp tục kiểm tra bẫy 2 (<= 0). Nếu dính thì dùng lệnh continue để bỏ qua các lệnh vẽ sơ đồ phía dưới và nhảy sang xét phòng tiếp theo.

# Nếu dữ liệu qua được hết các bẫy trên (tức là hợp lệ), dùng 2 vòng lặp for lồng nhau (vòng ngoài chạy theo số hàng, vòng trong chạy theo số ghế) để in dấu *.

# Thiết kế thuật toán (Luồng chương trình):

# Nhập tổng số phòng.

# Nếu số phòng <= 0: In lỗi, dừng.

# Nếu hợp lệ: Bắt đầu lặp từ phòng 1 đến hết tổng số phòng.

# Nhập số hàng và số ghế cho phòng hiện tại.

# Nếu hàng > 10 hoặc ghế > 10: In lỗi quá lớn, break.

# Nếu hàng <= 0 hoặc ghế <= 0: In lỗi không hợp lệ, continue.

# Lặp theo số hàng:

# Lặp theo số ghế: In * sát nhau.

# Xuống dòng khi hết 1 hàng.

room_count = int(input("Nhập số lượng phòng học cần kiểm tra: "))

if room_count <= 0:
    print("Số lượng phòng học không hợp lệ")
else:
    for room in range(1, room_count + 1):
        print(f"\nPhòng {room}:")
        row_count = int(input("Nhập số hàng ghế: "))
        seat_count = int(input("Nhập số ghế trên mỗi hàng: "))
        
        if row_count > 10 or seat_count > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break
            
        if row_count <= 0 or seat_count <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue
            
        for row in range(row_count):
            for seat in range(seat_count):
                print("*", end=" ")
            print()