total_points = 100

def add_reward_points(current_points, points_earned):
    print(f"Đã cộng thêm {points_earned} điểm.")
    return current_points + points_earned

total_points = add_reward_points(total_points, 50)

print(f"Tổng điểm hiện tại của khách hàng: {total_points}")

#  Loại biến của total_points ở dòng 2:

# Đây là biến toàn cục (Global variable).

# Lý do: Nó được định nghĩa ở cấp cao nhất của mã nguồn (nằm ngoài cùng), không thuộc phạm vi của bất kỳ hàm nào, cho phép toàn bộ chương trình đều có thể nhìn thấy.

# Giải thích lỗi UnboundLocalError:

# Trong Python, nếu bạn thực hiện phép gán (=) cho một biến bên trong hàm, Python sẽ tự động coi biến đó là biến cục bộ (Local variable) của hàm đó.

# Tại dòng total_points = total_points + points_earned, phép gán khiến Python coi total_points là biến cục bộ. Tuy nhiên, ở vế phải, chương trình lại cố gọi giá trị của total_points cục bộ này để tính toán khi nó chưa từng được khởi tạo giá trị ban đầu bên trong hàm. Do đó hệ thống báo lỗi "sử dụng trước khi gán".

# Nếu chỉ đọc (print) biến toàn cục bên trong hàm:

# Chương trình không bị lỗi. Python cho phép các hàm truy cập và đọc giá trị của biến toàn cục một cách thoải mái, miễn là không thực hiện hành vi thay đổi (gán lại) giá trị của nó mà không khai báo trước.

# Cách sửa 1 (Dùng từ khóa):

# Từ khóa cần dùng là: global

# Dòng lệnh khai báo: global total_points

# Cách sửa 2 (Dùng hàm thuần túy - Pure Function):

# Sử dụng lệnh return để trả kết quả tính toán về cho nơi gọi hàm, giữ cho hàm độc lập hoàn toàn với môi trường bên ngoài.