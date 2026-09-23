total_amount = int(input("Nhập tổng tiền hóa đơn ban đầu: "))

if total_amount >= 500000:
    discount = int(total_amount * 0.1)
else:
    discount = 0

final_amount = total_amount - discount

print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print(f"Số tiền được giảm giá: {discount} VND")
print(f"Tổng tiền khách phải trả: {final_amount} VND")