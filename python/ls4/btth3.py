invoice_count = int(input("Nhập số lượng hóa đơn trong ca: "))
invoice_values = []

for i in range(1, invoice_count + 1):
    value = int(input(f"Nhập giá trị hóa đơn thứ {i}: "))
    invoice_values.append(value)

if invoice_values:
    max_value = max(invoice_values)
    min_value = min(invoice_values)

    print("————— KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE —————")
    print(f"Hóa đơn có giá trị cao nhất: {max_value} VND")
    print(f"Hóa đơn có giá trị thấp nhất: {min_value} VND")
