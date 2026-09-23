import random
full_name = input("Tên bệnh nhân: ")
gender = input("Tuổi bệnh nhân: ")
birthday = int(input("Năm sinh bệnh nhân: "))
phone = int(input("Số điện thoại: "))
email = input("Nhập Gmail: ")
symptom = input("Triệu chứng: ")
cost = int(input("Chi phí khám: "))

id_patitent ="BN" + str(birthday) + str(random.randint(100, 999))

print("---THẺ BỆNH NHÂN----")
print(f"Mã BN: {id_patitent}")

print(f"Tên: {full_name}")
print(f"Giới tính: {gender}")
print(f"Năm sinh: {birthday}")
print(f"Điện thoại: {phone}")
print(f"Email: {email}")
print(f"Triệu chứng: {symptom}")
print(f"Chi phí: {cost}")