# 1. Phân tích lỗi (Code Review)
# Vòng lặp Đa hình (Polymorphism):

# Trong Python, tính đa hình cho phép chúng ta gọi cùng một phương thức (use_ultimate()) trên các đối tượng khác nhau mà không cần biết chính xác loại cụ thể của đối tượng đó (Pháp sư hay Sát thủ). Vòng lặp for hero in team_heroes tận dụng tư duy Duck Typing ("Nếu nó đi như vịt và kêu như vịt, thì nó là vịt"): Hệ thống tin rằng bất cứ đối tượng nào trong danh sách đều có khả năng thực hiện phương thức use_ultimate().

# Hậu quả của việc báo lỗi muộn:

# Trong code cũ, đối tượng Assassin vẫn được khởi tạo thành công vì Python không ép buộc việc kế thừa phương thức. Lỗi NotImplementedError chỉ "văng" ra đúng khoảnh khắc lệnh hero.use_ultimate() được thực thi trong trận đấu.

# Đây là thảm họa vì lỗi xảy ra ở Runtime (lúc đang chơi). Người chơi có thể đã trải qua các bước tải game, vào trận, và chỉ khi tung chiêu thì game mới văng (crash), gây ức chế và làm hỏng trải nghiệm người dùng.

# Lợi ích của module abc:

# Khi sử dụng abc (Abstract Base Classes) và @abstractmethod, nếu lớp Assassin không ghi đè (override) phương thức, lỗi sẽ xuất hiện ngay tại thời điểm khởi tạo lớp hoặc khởi tạo đối tượng (Loading). Game sẽ thông báo lỗi ngay khi code được nạp vào bộ nhớ, giúp lập trình viên phát hiện và sửa sai trước khi game bắt đầu.

# Nguyên lý Fail Fast:

# Fail Fast giúp hệ thống dừng lại ngay lập tức khi phát hiện trạng thái không hợp lệ. Bằng cách áp dụng abstractmethod, chúng ta "ép" kiến trúc phải chặt chẽ. Nếu một lớp con không tuân thủ "hợp đồng" (contract) đã đặt ra ở lớp cha, chương trình sẽ không thể khởi chạy, ngăn chặn hoàn toàn các lỗi tiềm ẩn nguy hiểm phát sinh trong quá trình vận hành thực tế.


from abc import ABC, abstractmethod

# Lớp cha: Khuôn mẫu Tướng (Abstract Base Class)
class Hero(ABC):
    @abstractmethod
    def use_ultimate(self):
        """Phương thức trừu tượng yêu cầu các lớp con phải ghi đè"""
        pass

# Lớp con 1: Pháp Sư
class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")

# Lớp con 2: Sát Thủ (Đã sửa lỗi - ghi đè đúng phương thức)
class Assassin(Hero):
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")

# --- KỊCH BẢN KIỂM THỬ ---
print("--- LOADING TRẬN ĐẤU ---")
# Các tướng đều đã tuân thủ đúng "hợp đồng"
team_heroes = [Mage(), Assassin()] 
print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")
# Vòng lặp Đa hình
for hero in team_heroes:
    hero.use_ultimate()