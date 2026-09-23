# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng bị nhập sai
express_orders[2] = "GE102-UPDATE"

# Xóa đơn hàng bị khách hủy
express_orders.remove('GE103-CANCEL')

# Lấy đơn hàng đầu tiên ra để bắt đầu giao
current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)

# Hiệu ứng dịch chuyển chỉ số (Index): Khi chèn thêm một dữ liệu vào vị trí đầu tiên (số 0), 
# toàn bộ các dữ liệu cũ bị đẩy lùi về sau một bước (chỉ số tự động cộng thêm 1). 
# Do đó, nếu tiếp tục gọi vị trí cũ để chỉnh sửa, bạn sẽ thao tác nhầm lên một dữ liệu khác. 
# Dữ liệu vốn ở vị trí số 1 lúc này đã bị đẩy xuống vị trí số 2.

# Sai lầm khi xóa bằng con số cố định: Chiều dài danh sách liên tục thay đổi do thao tác chèn hoặc thêm. 
# Việc đếm thủ công và xóa bằng một vị trí cố định sẽ gây lỗi xô lệch. 
# Tư duy an toàn hơn là yêu cầu hệ thống tìm và xóa trực tiếp dựa trên chính xác giá trị tên của dữ liệu đó.

# Nguyên tắc rút dữ liệu ra khỏi mảng: Theo mặc định, nếu lệnh rút không được cung cấp một con số vị trí cụ thể, 
# hệ thống sẽ luôn bốc dữ liệu nằm ở vị trí cuối cùng. Để lấy dữ liệu đầu tiên ra xử lý theo logic hàng đợi (ai đến trước phục vụ trước), 
# bắt buộc phải chỉ định rõ con số 0.