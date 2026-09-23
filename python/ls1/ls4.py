ma_bn = input("Nhập mã bệnh nhân (VD: BN999): ")
nhiet_do_raw = input("Nhập nhiệt độ cơ thể (VD: 37.5): ")
nhip_tim_raw = input("Nhập nhịp tim (VD: 85): ")

nhiet_do = float(nhiet_do_raw)
nhip_tim = int(nhip_tim_raw)

print("\n--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---")
print(f"Mã bệnh nhân: {ma_bn}")

print(f"Nhiệt độ cơ thể: {nhiet_do} độ C")
print(f"=> Kiểu dữ liệu hệ thống ghi nhận: {type(nhiet_do)}")

print(f"Nhịp tim: {nhip_tim} nhịp/phút")
print(f"=> Kiểu dữ liệu hệ thống ghi nhận: {type(nhip_tim)}")

print("-" * 50)
print("Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!")