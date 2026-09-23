import sys

patient_name = input("Nhập tên bệnh nhân: ")
birth_year = int(input("Nhập năm sinh: "))
days_sick = int(input("Nhập số ngày bị bệnh: "))
temperature = float(input("Nhập nhiệt độ cơ thể (°C): "))
exam_fee = float(input("Nhập chi phí khám: "))

if not patient_name.strip() or birth_year < 1900 or birth_year > 2026 or days_sick < 0 or temperature < 30 or temperature > 45 or exam_fee <= 0:
    print("Dữ liệu không hợp lệ.")
    sys.exit()

age = 2026 - birth_year
surcharge = exam_fee * 0.1
total_fee = exam_fee + surcharge

if temperature > 38 and days_sick > 3:
    health_status = "Nguy hiểm"
elif temperature > 38:
    health_status = "Sốt cao"
elif temperature > 37.5:
    health_status = "Sốt nhẹ"
else:
    health_status = "Bình thường"

if health_status == "Nguy hiểm":
    if age > 60:
        priority_level = "Cấp cứu"
    else:
        priority_level = "Ưu tiên cao"
else:
    priority_level = "Bình thường"

cost_level = "Cao" if total_fee > 500000 else "Thấp"

print("\n--- KẾT QUẢ ---")
print(f"Tên: {patient_name}")
print(f"Tuổi: {age}")
print(f"Nhiệt độ: {temperature:.1f} °C")
print(f"Số ngày bệnh: {days_sick}\n")

print(f"Tình trạng: {health_status}")
print(f"Mức độ ưu tiên: {priority_level}\n")

print(f"Tổng chi phí: {total_fee:.1f} VND")
print(f"Mức chi phí: {cost_level}")
