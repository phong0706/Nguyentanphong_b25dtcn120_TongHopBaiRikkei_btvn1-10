def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total

order_total = calculate_final_price(100000, 0.1, 15000)
final_payment = order_total + 5000
print("Khách hàng cần thanh toán:", final_payment)


# Dựa vào định nghĩa hàm def calculate_final_price(price, discount, shipping_fee):, Python sẽ nhận các giá trị truyền vào theo đúng thứ tự vị trí (Positional Arguments). Do đó, ở dòng gọi hàm calculate_final_price(100000, 15000, 0.1):

# Giá trị 15000 đang bị gán nhầm cho tham số discount (tỉ lệ giảm giá).

# Giá trị 0.1 đang bị gán nhầm cho tham số shipping_fee (phí giao hàng).

# 2. Sự sai lệch của công thức toán học
# Công thức gốc trong chương trình là: total = price - (price * discount) + shipping_fee.
# Do việc gán sai vị trí tham số ở trên, hệ thống đã thay số và thực hiện phép tính như sau:

# Bước 1 (Phép nhân): 100000 * 15000 = 1500000000 (1.5 tỷ).

# Bước 2 (Phép trừ và cộng): 100000 - 1500000000 + 0.1 = -1499999999.9.
# Chính phép nhân khổng lồ do sai tham số này đã khiến kết quả bị âm nặng.

# 3. Nguyên nhân gây ra lỗi TypeError
# Lỗi TypeError (không hỗ trợ phép toán + giữa NoneType và int) xuất hiện ở dòng final_payment = order_total + 5000 vì chương trình đang cố gắng lấy một biến không mang giá trị số (biến order_total đang là kiểu NoneType) để cộng với một số nguyên là 5000.

# 4. Giá trị hiện tại của biến order_total
# Biến order_total hiện tại đang mang giá trị là None.
# Nguyên nhân là do hàm calculate_final_price bên trên không có lệnh return ở cuối cùng. Trong ngôn ngữ Python, nếu một hàm thực thi xong mà không có lệnh trả về kết quả cụ thể, nó sẽ tự động trả về giá trị mặc định là None.

# 5. Sự khác biệt giữa print(total) và return total
# print(total): Chỉ làm nhiệm vụ hiển thị con số ra màn hình (Console) để người dùng nhìn thấy. Chương trình (máy tính) không lưu lại kết quả này, nên bạn không thể mang kết quả đó đi cộng trừ nhân chia tiếp.

# return total: Là cách để hàm "giao lại" kết quả tính toán cho phần chương trình bên ngoài. Khi dùng return, bạn có thể lấy kết quả đó lưu vào một biến khác (như biến order_total) để tái sử dụng trong các dòng lệnh tiếp theo.