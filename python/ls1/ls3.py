print("=== HỆ THỐNG TIẾP NHẬN BỆNH NHÂN MỚI ===")

ho_ten = input("Nhập họ và tên bệnh nhân: ")
ma_ba = input("Nhập mã bệnh án (VD: BN1024, BA9901...): ")
khoa_kham = input("Nhập Khoa/Phòng khám chỉ định: ")

print("\n" + "-" * 60)
print("               PHIẾU KHÁM BỆNH ĐIỆN TỬ")
print("-" * 60)

print(f"Bệnh nhân: {ho_ten} - Mã BA: {ma_ba} - Chuyển tới: {khoa_kham}")

print("-" * 60)