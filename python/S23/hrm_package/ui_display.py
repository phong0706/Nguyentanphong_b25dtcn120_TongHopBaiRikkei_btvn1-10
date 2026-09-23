from tabulate import tabulate

def display_records(attendance_book):
    headers = ["Mã NV", "Tên Nhân Viên", "Giờ Vào", "Giờ Ra"]
    table_data = []
    for emp in attendance_book:
        time_out = emp["times"][1] if emp["times"][1] is not None else "[Đang làm việc]"
        table_data.append([emp["id"], emp["name"], emp["times"][0], time_out])
    print("--- BẢNG CHẤM CÔNG ---")
    print(tabulate(table_data, headers="firstrow", tablefmt="grid"))
