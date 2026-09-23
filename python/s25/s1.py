# Lớp cha: Nhân vật cơ bản
class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

# Lớp con: Chiến binh cận chiến
class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        # Sửa lỗi: Gọi super() để kế thừa thuộc tính từ lớp cha
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        return self.attack_power + self.bonus_armor

    # Sửa lỗi: Định nghĩa toán tử so sánh lớn hơn
    def __gt__(self, other):
        return self.get_total_power() > other.get_total_power()

# --- KỊCH BẢN MATCHMAKING ĐÃ SỬA LỖI ---
w1 = Warrior("Arthur", 1000, 150, 50)  # Tổng: 200
w2 = Warrior("Lancelot", 900, 180, 10) # Tổng: 190

# In thông báo xuất trận
print(f"Chiến binh {w1.name} xuất trận!")

# So sánh sức mạnh bằng toán tử >
if w1 > w2:
    print(f"{w1.name} mạnh hơn {w2.name}!")
else:
    print(f"{w2.name} mạnh hơn hoặc hòa!")


# 1. Phân tích lỗi (Code Review)
# Tại sao lỗi AttributeError xảy ra?

# Lớp con Warrior đã định nghĩa hàm __init__ riêng nhưng lại không gọi hàm khởi tạo của lớp cha Character. Do đó, các thuộc tính name, hp, attack_power chưa từng được tạo ra cho đối tượng Warrior. Khi chương trình cố gắng truy cập w1.name, Python báo lỗi vì thuộc tính này hoàn toàn không tồn tại. Lập trình viên đã thiếu việc gọi super().__init__(name, hp, attack_power) trong hàm khởi tạo của Warrior.

# Cách thay thế super():

# Bạn có thể gọi trực tiếp lớp cha thông qua tên lớp: Character.__init__(self, name, hp, attack_power). Tuy nhiên, cách này không được khuyến khích vì nó làm mã nguồn kém linh hoạt và khó bảo trì khi thay đổi cấu trúc kế thừa.

# Lỗi toán tử:

# Khi chạy dòng if w1 > w2, lỗi TypeError sẽ xuất hiện (cụ thể là 'not supported between instances of 'Warrior' and 'Warrior').

# Dấu > vô tác dụng vì Python không biết làm thế nào để so sánh hai đối tượng tùy chỉnh. Nó không tự hiểu rằng "sức mạnh" được tính bằng cách cộng attack_power và bonus_armor. Chúng ta phải định nghĩa logic này cho nó.

# Dunder method cần thiết:

# Bạn cần khai báo Magic method (hay còn gọi là Dunder method) là __gt__ (viết tắt của Greater Than).

# Hàm này nhận vào 2 tham số: self (đối tượng bên trái dấu >) và other (đối tượng bên phải dấu >).