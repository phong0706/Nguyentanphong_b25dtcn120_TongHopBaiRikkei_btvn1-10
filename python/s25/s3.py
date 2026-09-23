# 1. Phân tích và thiết kế giải pháp
# Sơ đồ cấu trúc:

# Champion (Lớp trừu tượng - ABC): Là khuôn mẫu cha, chứa các thuộc tính chung (id, name, hp, atk) và phương thức trừu tượng calculate_skill_damage().

# Warrior & Mage (Lớp con): Kế thừa từ Champion. Mỗi lớp thực hiện ghi đè (override) phương thức calculate_skill_damage() theo công thức riêng của hệ tộc đó.

# Phân tích Đa hình (Polymorphism):

# Hàm calculate_skill_damage() thể hiện tính đa hình vì cùng một tên phương thức nhưng hành vi thực thi khác nhau tùy thuộc vào loại đối tượng (Warrior tính theo giáp, Mage tính theo hệ số phép). Khi hệ thống mở rộng thêm tướng mới như Assassin hay Ranger, ta chỉ cần tạo class mới kế thừa từ Champion mà không cần sửa đổi logic của các class đã có, giúp hệ thống cực kỳ linh hoạt (nguyên tắc Open/Closed).

# Phân tích Nạp chồng toán tử:

# __add__: Khi thực hiện cộng (ví dụ: tong = 0 + champion1), Python gọi __add__ của đối tượng. Ta định nghĩa để hàm này trả về giá trị chiến lực, giúp việc duyệt qua danh sách và tính tổng trở nên dễ dàng bằng một vòng lặp for.

# __gt__: Cho phép so sánh trực tiếp obj1 > obj2, giúp việc sắp xếp hoặc phân định thắng thua trong game trở nên tường minh, dễ đọc.

from abc import ABC, abstractmethod

class Champion(ABC):
    """Lớp trừu tượng cơ bản cho mọi quân cờ."""
    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name
        self.base_hp = max(100, base_hp) # Bẫy 2: Xử lý giá trị <= 0
        self.base_atk = max(100, base_atk)

    @abstractmethod
    def calculate_skill_damage(self):
        pass

    def get_combat_power(self):
        return self.base_hp + (self.calculate_skill_damage() * 1.5)

    def __add__(self, other):
        # Cho phép cộng dồn với số hoặc với đối tượng Champion khác
        other_val = other.get_combat_power() if isinstance(other, Champion) else other
        return self.get_combat_power() + other_val

    def __radd__(self, other): # Hỗ trợ cộng dồn từ 0 + obj
        return self.__add__(other)

    def __gt__(self, other):
        return self.get_combat_power() > other.get_combat_power()

class Warrior(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, shield_bonus):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return (self.base_atk * 2) + self.shield_bonus

class Mage(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, ability_power):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power

# --- HỆ THỐNG QUẢN LÝ ---
champion_pool = {
    "WAR01": Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
    "WAR02": Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
    "MAG01": Mage("MAG01", "Rikkei Wizard", 800, 500, 1.5)
}

def display_pool():
    print(f"{'Mã':<7} | {'Tên tướng':<18} | {'Hệ':<8} | {'HP':<5} | {'ATK':<5} | {'Chỉ số riêng':<15} | {'Chiến lực'}")
    print("-" * 100)
    for c in champion_pool.values():
        extra = f"Armor: {c.shield_bonus}" if isinstance(c, Warrior) else f"Mana: {c.ability_power}"
        print(f"{c.champion_id:<7} | {c.name:<18} | {type(c).__name__:<8} | {c.base_hp:<5} | {c.base_atk:<5} | {extra:<15} | {int(c.get_combat_power())}")