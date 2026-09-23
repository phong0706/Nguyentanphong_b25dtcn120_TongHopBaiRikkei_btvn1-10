# Dữ liệu đầu vào (Input):

# Lựa chọn menu: Ký tự do người dùng nhập (cần chuyển đổi sang kiểu số nguyên Integer hoặc xử lý linh hoạt dưới dạng chuỗi String để chống lỗi nhập sai).

# Mã sản phẩm: Kiểu chuỗi ký tự (String). Cần lưu ý các khoảng trắng thừa do thao tác gõ phím.

# Số lượng mua / nhập thêm: Kiểu chuỗi ký tự được nhập từ bàn phím, sau đó bắt buộc phải ép kiểu sang số nguyên (Integer).

# Dữ liệu đầu ra (Output):

# Giao diện văn bản: Menu, các thông báo lỗi, thông báo thành công tương tác trực tiếp với người dùng.

# Dữ liệu hiển thị: Danh sách sản phẩm được định dạng chuỗi nội suy (để gắn các biến vào thẳng chuỗi) kèm theo trạng thái tồn kho được tính toán động (dynamic).

# Số liệu thống kê: Tính toán tổng doanh thu của toàn cửa hàng và xác định tên sản phẩm bán chạy nhất.

product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")
    print("===========================================")
    
    user_input = input("Mời bạn nhập lựa chọn (1-5): ").strip()
    try:
        choice = int(user_input)
    except ValueError:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
        
    match choice:
        case 1:
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("\nDanh sách sản phẩm hiện tại:")
                for index, sp in enumerate(product_list, start=1):
                    if sp["quantity"] == 0:
                        trang_thai = "Hết hàng"
                    elif sp["quantity"] <= 5:
                        trang_thai = "Sắp hết hàng"
                    else:
                        trang_thai = "Còn hàng"
                        
                    print(f"{index}. Mã SP: {sp['product_id']} | Tên: {sp['product_name']} | Giá: {sp['price']} | Tồn kho: {sp['quantity']} | Đã bán: {sp['sold']} | Trạng thái: {trang_thai}")
        
        case 2:
            ma_sp = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
            tim_thay = False
            
            for sp in product_list:
                if sp["product_id"] == ma_sp:
                    tim_thay = True
                    try:
                        so_luong_mua = int(input("Nhập số lượng khách mua: "))
                        
                        if so_luong_mua <= 0:
                            print("Số lượng mua không hợp lệ!")
                        elif so_luong_mua > sp["quantity"]:
                            print("Số lượng trong kho không đủ để bán!")
                        else:
                            sp["quantity"] -= so_luong_mua
                            sp["sold"] += so_luong_mua
                            thanh_tien = so_luong_mua * sp["price"]
                            print(f"Bán hàng thành công! Khách hàng cần thanh toán: {thanh_tien} VNĐ")
                    except ValueError:
                        print("Số lượng mua không hợp lệ!")
                    break
                    
            if not tim_thay:
                print("Không tìm thấy sản phẩm cần bán!")

        case 3:
            ma_sp = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
            tim_thay = False
            
            for sp in product_list:
                if sp["product_id"] == ma_sp:
                    tim_thay = True
                    try:
                        so_luong_nhap = int(input("Nhập số lượng nhập thêm: "))
                        
                        if so_luong_nhap <= 0:
                            print("Số lượng nhập kho không hợp lệ!")
                        else:
                            sp["quantity"] += so_luong_nhap
                            print(f"Nhập thêm {so_luong_nhap} sản phẩm {sp['product_name']} thành công. Tồn kho mới: {sp['quantity']}")
                    except ValueError:
                        print("Số lượng nhập kho không hợp lệ!")
                    break
                    
            if not tim_thay:
                print("Không tìm thấy sản phẩm cần Nhập kho!")

        case 4:
            tong_doanh_thu = 0
            max_da_ban = 0
            ten_sp_ban_chay = "Chưa có"
            
            print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            
            for index, sp in enumerate(product_list, start=1):
                doanh_thu_sp = sp["price"] * sp["sold"]
                tong_doanh_thu += doanh_thu_sp
                
                if sp["sold"] > max_da_ban:
                    max_da_ban = sp["sold"]
                    ten_sp_ban_chay = sp["product_name"]
                    
                print(f"{index}. {sp['product_name']} | Đã bán: {sp['sold']} | Doanh thu: {doanh_thu_sp}")
            
            print("-------------------------------------------")
            if tong_doanh_thu == 0:
                print("Chưa có doanh thu phát sinh.")
            else:
                print(f"Tổng doanh thu: {tong_doanh_thu}")
                print(f"Sản phẩm bán chạy nhất: {ten_sp_ban_chay}")

        case 5:
            print("Thoát chương trình.")
            break 
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")