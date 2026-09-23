branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

report_data = []

for branch in range(1, branch_count + 1):
    branch_revenues = []
    for month in range(1, month_count + 1):
        revenue = int(input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: "))
        branch_revenues.append(revenue)
    report_data.append(branch_revenues)

print("\n--------- Kết quả ---------")
for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        print(f"Chi nhánh {branch}, tháng {month}: {report_data[branch - 1][month - 1]} triệu đồng")

# 1. Phân tích lỗi

# Vì sao báo cáo không gom dữ liệu theo chi nhánh? Lỗi nằm ở việc đặt sai thứ tự vòng lặp lồng nhau. Code cũ đang đặt vòng lặp month ở ngoài và vòng lặp branch ở trong. Do đó, chương trình sẽ khóa cố định tháng 1, sau đó chạy qua toàn bộ các chi nhánh rồi mới tăng lên tháng 2. Kết quả là dữ liệu bị gom theo tháng chứ không phải theo chi nhánh.

# Vòng lặp ngoài duyệt theo gì? Theo yêu cầu nghiệp vụ gom nhóm cho từng chi nhánh, vòng lặp ngoài bắt buộc phải duyệt theo chi nhánh (branch).

# Vòng lặp trong duyệt theo gì? Vòng lặp trong sẽ duyệt theo tháng (month) để điền đủ dữ liệu 3 tháng cho chi nhánh đang xét ở vòng lặp ngoài.