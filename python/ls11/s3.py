product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    print('===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====')
    print('1. Hiển thị danh sách sản phẩm')
    print('2. Thêm sản phẩm mới')
    print('3. Cập nhật thông tin sản phẩm')
    print('4. Xóa sản phẩm theo mã')
    print('5. Thoát chương trình')
    print('===========================================')
    
    user_input = input('Mời bạn nhập lựa chọn: ')
    
    try:
        choice = int(user_input)
    except ValueError:
        print('Lỗi!. Vui lòng chọn lại')
        continue
        
    match choice:
        case 1:
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("Danh sách sản phẩm hiện tại:")
                for index, product in enumerate(product_list, start=1):
                    print(f"{index}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} | Số lượng: {product['quantity']}")     
        case 2:
            p_id = input("Nhập mã sản phẩm: ").strip().upper()
            
            is_duplicate = False
            for product in product_list:
                if product["product_id"] == p_id:
                    is_duplicate = True
                    break
            
            if is_duplicate:
                print("Lỗi: Mã sản phẩm đã tồn tại trên hệ thống!")
            else:
                p_name = input("Nhập tên sản phẩm: ").strip()
                try:
                    p_price = int(input("Nhập giá sản phẩm: "))
                    p_quantity = int(input("Nhập số lượng sản phẩm: "))
                    
                    if p_price <= 0 or p_quantity <= 0:
                        print("Lỗi: Giá bán và số lượng phải là số nguyên dương!")
                    else:
                        new_product = {
                            "product_id": p_id,
                            "product_name": p_name,
                            "price": p_price,
                            "quantity": p_quantity
                        }
                    
                        product_list.append(new_product)
                        print("Thêm sản phẩm thành công!")
                except ValueError:
                    print("Lỗi: Giá bán và số lượng nhập vào phải là ký tự số!")
        case 3:
            p_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            
            found = False
            
            for product in product_list:
                if product["product_id"] == p_id:
                    found = True
                    print(f"--> Đang cập nhật cho sản phẩm: {product['product_name']}")
                    
                    new_name = input("Nhập tên sản phẩm mới: ").strip()
                    try:
                        new_price = int(input("Nhập giá sản phẩm mới: "))
                        new_quantity = int(input("Nhập số lượng tồn kho mới: "))
                        
                        if new_price <= 0 or new_quantity <= 0:
                            print("Lỗi: Giá và số lượng cập nhật phải lớn hơn 0!")
                        else:
                            product["product_name"] = new_name
                            product["price"] = new_price
                            product["quantity"] = new_quantity
                            print("Cập nhật thông tin sản phẩm thành công!")
                    except ValueError:
                        print("Lỗi: Giá bán và số lượng nhập vào phải là ký tự số!")
                    break 
                    
            if not found:
                print("Không tìm thấy mã sản phẩm cần cập nhật!")
        case 4:
            p_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
            found = False
            
            for product in product_list:
                if product["product_id"] == p_id:
                    # Dùng hàm .remove() để xóa dictionary này ra khỏi list sản phẩm
                    product_list.remove(product)
                    print("Xóa sản phẩm thành công!")
                    found = True
                    break
                    
            if not found:
                print("Không tìm thấy mã sản phẩm cần xoá!")
        case 5:
            print('Đã thoát chương trình')
            break
        case _:
            print('Lỗi!. Vui lòng chọn lại')