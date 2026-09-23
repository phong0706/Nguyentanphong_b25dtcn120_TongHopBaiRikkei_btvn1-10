# Phân tích lỗi
# Tuple product_info ban đầu có bao nhiêu phần tử?
# Tuple này có 4 phần tử (bao gồm mã sản phẩm, tên sản phẩm, kích cỡ và giá bán).

# Phần tử "SP001" đang nằm ở index nào?
# Nằm ở index 0.

# Vì sao dòng product_code = product_info[1] lấy sai mã sản phẩm?
# Vì Python đánh chỉ mục (index) bắt đầu từ 0. Việc gọi index 1 sẽ lấy phần tử thứ hai của tuple là "Áo polo nam" thay vì phần tử đầu tiên là "SP001".

# Phần tử "Áo polo nam" đang nằm ở index nào?
# Nằm ở index 1.

# Vì sao dòng product_name = product_info[2] lấy sai tên sản phẩm?
# Bởi vì index 2 sẽ trỏ tới phần tử thứ ba trong tuple, tức là "Size L", chứ không phải tên sản phẩm.

# Vì sao dòng product_length = product_info.length() gây lỗi?
# Kiểu dữ liệu tuple trong Python không có phương thức .length(). Khi bạn cố gắng gọi một phương thức không tồn tại, trình thông dịch sẽ báo lỗi AttributeError.

# Muốn đếm số phần tử trong tuple, cần dùng hàm nào?
# Cần sử dụng hàm tích hợp sẵn là len().

# Vì sao dòng product_info[3] = 279000 không hợp lệ?
# Vì tuple là một kiểu dữ liệu bất biến (immutable). Khi đã được khởi tạo, bộ nhớ của tuple bị đóng băng và bạn không thể can thiệp vào các giá trị bên trong.

# Tuple có cho phép sửa trực tiếp phần tử không?
# Không. Cấu trúc của tuple không cho phép sửa đổi, thêm mới hay xóa trực tiếp bất kỳ phần tử nào.

# Muốn cập nhật giá bán từ 299000 thành 279000, cần xử lý như thế nào?
# Do tính chất bất biến, bạn bắt buộc phải tạo ra một tuple hoàn toàn mới. Có hai hướng tư duy phổ biến để giải quyết:

# Tạo tuple mới bằng cách ghép các giá trị cũ lấy qua index (từ index 0 đến 2) cùng với giá trị giá bán mới (279000).

# Chuyển đổi tạm thời tuple hiện tại sang kiểu danh sách (list), tiến hành gán lại giá trị mới tại index 3 trên list đó, sau cùng ép kiểu list trở lại thành tuple và gán lại cho biến ban đầu.

product_info = ("SP001", "Áo polo nam", "Size L", 299000)

product_code = product_info[0]

product_name = product_info[1]

product_length = len(product_info)

product_list = list(product_info)
product_list[3] = 279000
product_info_updated = tuple(product_list)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info_updated)