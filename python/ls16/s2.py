yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]


def update_prescription(old_prescription):
    new_prescription = old_prescription.copy()

    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
     
    new_prescription.append("Oresol")
    
    return new_prescription
    
today_prescription = update_prescription(yesterday_prescription)

print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)

# . Tại sao append("Oresol") lại làm đổi cả đơn thuốc hôm qua? Bản chất của new_prescription = old_prescription là gì?

# Bản chất của phép gán dấu bằng (=) đối với List không phải là "tạo ra một bản photocopy mới". Nó giống như việc bạn dán thêm một cái nhãn tên mới lên cùng một chiếc hộp duy nhất. Dù bạn gọi nó là "đơn thuốc hôm qua" hay "đơn thuốc hôm nay", cả hai cái tên này đều đang trỏ chung về một vùng nhớ duy nhất trong máy tính. Do đó, khi bạn nhét thêm "Oresol" vào hộp, dù gọi bằng tên nào thì chiếc hộp đó cũng đã bị thay đổi.

# 2. Làm sao để tạo một "bản sao" độc lập của List?
# Để tạo một chiếc hộp mới y hệt mà không dính dáng gì đến hộp cũ, bạn có thể dùng một trong các cách sau:

# Dùng hàm copy: new_list = old_list.copy()

# Dùng kỹ thuật cắt lát (slicing): new_list = old_list[:]

# Dùng hàm list(): new_list = list(old_list)

# 3. Tại sao lệnh replace("Panadol", "Paracetamol") không có tác dụng?

# Trong Python, chuỗi (String) có tính "bất biến" (immutable) – nghĩa là một khi đã tạo ra thì không thể sửa chữa trực tiếp nó được. Khi bạn gọi hàm replace(), hệ thống sẽ nặn ra một chuỗi "Paracetamol" hoàn toàn mới tinh. Tuy nhiên, vì đoạn code cũ không có lệnh nào để "bắt" và lưu lại chuỗi mới này, nó liền bị máy tính ném đi mất, và danh sách gốc vẫn giữ khư khư chữ "Panadol".

# 4. Cần sửa cú pháp ở câu 3 như thế nào?

# Bạn cần cầm lấy chuỗi mới đó và nhét đè lại vào đúng vị trí số 0 của danh sách.

# Cú pháp đúng: new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")