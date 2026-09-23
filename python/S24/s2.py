# Hậu quả của việc để thuộc tính điểm tự do (public)
# Việc để points là public phá vỡ nguyên tắc Đóng gói (Encapsulation). Hậu quả đối với hệ thống rất nghiêm trọng:

# Về cơ sở dữ liệu: Hệ thống sẽ lưu trữ "dữ liệu rác" (garbage data) như số âm hoặc chuỗi văn bản. Điều này làm sai lệch báo cáo tài chính và dữ liệu khách hàng.

# Về logic tính toán: Các phép cộng trừ điểm sau này (ví dụ: points += 100) sẽ lập tức gây lỗi (crash) nếu giá trị hiện tại là một chuỗi văn bản, khiến toàn bộ quy trình thanh toán của thu ngân bị đình trệ.

# Decorator để tạo "bộ lọc" dữ liệu
# Để kiểm duyệt dữ liệu gán vào biến đã che giấu __points, chúng ta sử dụng Decorator @property (để tạo hàm đọc/getter) và @<tên_thuộc_tính>.setter (để tạo hàm ghi/setter). Trong trường hợp này, hàm ghi sẽ được trang bị decorator là @points.setter.

# Lý do tham số self bị dư thừa trong hàm kiểm tra Voucher
# self đại diện cho một bản thể (object) cụ thể của lớp. Hàm is_eligible_for_voucher chỉ thực hiện một phép so sánh toán học đơn giản (bill_amount >= 200000) mà không hề đọc hay ghi bất kỳ thông tin nào của khách hàng (như tên hay số điểm). Việc ép phải có self buộc hệ thống phải tạo ra một đối tượng thẻ thành viên dư thừa, làm tốn bộ nhớ và sai lệch về mặt ý nghĩa nghiệp vụ (khách vãng lai không có thẻ vẫn có thể cần kiểm tra hóa đơn).

# Decorator cho hàm tiện ích độc lập

# Decorator cần dùng: Để gọi hàm trực tiếp từ tên Lớp mà không cần tạo object, ta dùng @staticmethod.

# Sự khác biệt so với @classmethod: * @staticmethod biến phương thức thành một hàm thông thường nằm gọn trong không gian của Lớp. Nó không tự động nhận bất kỳ tham số ngầm định nào (không có self, cũng không có cls).

# @classmethod luôn nhận tham số ngầm định đầu tiên là chính Lớp đó (cls). Nó thường được dùng khi bạn muốn thay đổi thuộc tính chung của toàn bộ Lớp hoặc tạo ra các hàm khởi tạo nhà máy (Factory methods).





class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.points = points  

    @property
    def points(self):
        return self.__points

    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    def add_points(self, amount):
        self.points += amount

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000


print("=== KHỞI TẠO THẺ ===")
card1 = MemberCard("Le Van C", 100)
print(f"Khách hàng: {card1.customer_name} | Điểm khởi tạo: {card1.points}\n")

print("=== TEST LỖI DATA INTEGRITY ===")
# 1. Thu ngân gõ nhầm, gán điểm thành số âm hoặc chuỗi
print("Thao tác: Gán điểm = -50")
card1.points = -50          # Output: Dữ liệu điểm không hợp lệ!

print("Thao tác: Gán điểm = 'một trăm'")
card1.points = "một trăm"   # Output: Dữ liệu điểm không hợp lệ!
print("")

print("=== TEST HÀM TIỆN ÍCH (STATIC METHOD) ===")
# 2. Thu ngân kiểm tra nhanh hóa đơn (Gọi thẳng từ Class, không cần object)
result = MemberCard.is_eligible_for_voucher(250000)

print("=== KẾT QUẢ CUỐI CÙNG ===")
print(f"Khách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points} (Không bị thay đổi bởi dữ liệu rác)")
print(f"Hóa đơn 250k có được tặng Voucher không? {result}")