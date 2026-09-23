print("--Phong btap--")

ten_nv = input("Nhập tên nhân viên: ")
chuc_vu = input("Nhập chức vụ (Giam doc/Truong phong/Nhan vien): ").lower()
ngay_cong = int(input("Nhập số ngày công của tháng: "))

phu_cap = 0
if chuc_vu == "giam doc" or chuc_vu == "giám đốc":
    phu_cap = 5000000
elif chuc_vu == "truong phong" or chuc_vu == "trưởng phòng":
    phu_cap = 3000000
else:
    phu_cap = 1000000 

luong_co_ban = 800000 * ngay_cong
tong_luong = luong_co_ban + phu_cap

if ngay_cong > 25:
    tong_luong = tong_luong + (tong_luong * 0.10) 

print(f"\nThông tin lương của nhân viên {ten_nv}:")
print(f"- Chức vụ: {chuc_vu.title()}")
print(f"- Số ngày công: {ngay_cong}")
print(f"- Tổng lương nhận được: {tong_luong:,.0f} VNĐ\n")