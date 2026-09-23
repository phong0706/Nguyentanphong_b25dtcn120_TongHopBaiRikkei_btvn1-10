# Danh sách đơn hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
delivery_orders.append("GE004")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
delivery_orders.insert(0, "GE000")

# Sửa mã đơn hàng GE002 thành GE002-UPDATED
delivery_orders[2] = "GE002-UPDATED"

# Xóa đơn hàng bị khách hủy
delivery_orders.remove('GE003-CANCEL')

# Lấy đơn hàng cuối cùng ra để bàn giao cho tài xế khác
delivery_orders.append(delivery_orders.pop())

transferred_order = delivery_orders

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)

# 1. Lệnh insert(0, "GE000") làm gì?Đáp: Thêm thằng "GE000" vào đầu hàng. Mấy thằng cũ bị đẩy lùi ra sau 1 bước.
# 2. Vì sao lệnh delivery_orders = "GE002-UPDATED" sửa sai?Đáp: Vì lúc này "GE002" bị đẩy xuống vị trí số 2 rồi. 
# Sửa vị trí số 1 là sửa nhầm thằng "GE001".

# 3. Sau khi chèn "GE000", "GE002" ở index nào?Đáp: Index 2 (vị trí thứ 3 trong danh sách vì Python đếm từ 0).
# 4. Vì sao delivery_orders.remove(3) bị lỗi?Đáp: Vì hàm remove() đi tìm giá trị cụ thể để xóa. Trong list toàn chữ, không có số 3 nào nên Python báo lỗi.
# 5. Hàm remove() xóa theo giá trị hay vị trí?Đáp: Xóa theo giá trị (bỏ cái gì vào là nó tìm đúng cái đó để xóa).
# 6. Viết lệnh xóa "GE003-CANCEL" thế nào?Đáp: delivery_orders.remove("GE003-CANCEL")
# 7. Phương thức pop() có tác dụng gì?Đáp: Bốc một phần tử ra khỏi list (mặc định là thằng cuối) và cầm trên tay để dùng tiếp.
# 8. Vì sao dòng print(transferred_order) bị lỗi?Đáp: Vì bạn chưa khai báo biến transferred_order. Chưa tạo lấy gì mà in.
# 9. Muốn lưu đơn hàng vừa pop() thì viết thế nào?Đáp: Gán nó vào biến: transferred_order = delivery_orders.pop()
