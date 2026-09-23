class CoffeeOrder:
    vat_rate = 0.10

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0

    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    @property
    def total_amount(self):
        return self.__total_amount

    def calculate_final_bill(self):
        return self.total_amount + (self.total_amount * self.vat_rate)

    @classmethod
    def update_vat_rate(cls, new_rate):
        cls.vat_rate = new_rate


order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

order_table1.add_item(50000)
order_table2.add_item(30000)

try:
    order_table1.total_amount = 0
except AttributeError:
    print("Cảnh báo bảo mật: Không thể can thiệp gán đè tổng tiền!")

CoffeeOrder.update_vat_rate(0.08)

print(f"Tổng tiền Bàn 1 (sau VAT): {order_table1.calculate_final_bill()} VNĐ")
print(f"Thuế VAT đang áp dụng cho Bàn 1: {order_table1.vat_rate}")
print(f"Thuế VAT đang áp dụng cho Bàn 2: {order_table2.vat_rate}")



# Phân tích lỗi (Code Review)
# Vi phạm tính chất cốt lõi: Việc gán trực tiếp dữ liệu từ bên ngoài vi phạm nghiêm trọng Tính đóng gói (Encapsulation) trong Lập trình Hướng đối tượng. Tính chất này yêu cầu trạng thái bên trong của một đối tượng phải được bảo vệ, ngăn chặn các tác động tùy ý từ bên ngoài và chỉ cho phép tương tác thông qua các phương thức được kiểm soát.

# Kích hoạt Name Mangling: Để che giấu thuộc tính, bạn cần đổi tên biến thành __total_amount (thêm hai dấu gạch dưới ở đầu). Cơ chế này của Python sẽ tự động đổi tên biến ở hậu trường, khiến các lệnh gọi trực tiếp từ bên ngoài bị vô hiệu hóa.

# Chỉ định quyền Read-Only: Để hệ thống bên ngoài có thể xem được tổng tiền nhưng không thể sửa, ta sử dụng Decorator @property. Nó sẽ biến một phương thức thành một thuộc tính chỉ đọc (getter), nếu ai đó cố gắng gán giá trị mới (như toán tử =), Python sẽ lập tức báo lỗi và chặn lại.

# Bản chất của lỗi đồng bộ thuế: Khi gọi lệnh thay đổi thuế thông qua tham số self của một đối tượng (Instance), Python không hề cập nhật biến dùng chung của toàn hệ thống. Thay vào đó, nó tạo ra một biến hoàn toàn mới, mang tính cá nhân cho riêng đối tượng đó. Hành động này che khuất biến dùng chung đi, dẫn đến việc các đối tượng khác không nhận được sự thay đổi.

# Cấu trúc lại hàm đồng bộ: Để một phương thức có thể tác động đến thuộc tính chung của toàn bộ hệ thống (Class Attribute), ta phải đặt Decorator @classmethod lên trên phương thức đó, đồng thời thay thế tham số self bằng tham số cls. Điều này nói với Python rằng phương thức này đại diện cho toàn bộ khuôn mẫu, không phải cho một đối tượng cá biệt nào.