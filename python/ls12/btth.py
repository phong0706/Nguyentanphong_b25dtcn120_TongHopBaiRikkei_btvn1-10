cart_items = [
         {
            "id": "P001", 
            "name": "Dien thoai iPhone 15",
            "number": 1,
            "price": 25000000
         },
         {
            "id": "P002",
            "name": "Op lung Silicon", 
            "number": 2, 
            "price": 150000
         }
]

while True:
    print('===== SHOPEE CART MANAGEMENT SYSTEM ======')
    print('1. Xem chi tiêt giỏ hàng & Tính tổng tiên')
    print('2. Thêm sản phẩm mới / Cộng dồn số lượng')
    print('3. Cập nhật số lượng của một sản phẩm')
    print('4. Xóa sản phẩm khỏi giỏ hàng')
    print('5. Thoát chương trình')
    print('==========================================')
    
    try:
        choice = int(input('Mời bạn chọn chức năng: '))
    except ValueError:
        print('Lỗi! Vui lòng nhập lại')
        continue
        
    match choice:
        case 1:
            if len(cart_items) == 0:
                print('Danh sách sản phẩm đang trống !')
            else:
                print('Danh sách sản phẩm hiện tại')
                
                total_quantity = 0
                total_price = 0
                
                for index, item in enumerate(cart_items, start=1):
                    product_id = item['id']
                    product_name = item['name']
                    quantity = item['number']
                    price = item['price']
                    
                    subtotal = quantity * price
                    total_quantity += quantity
                    total_price += subtotal
                    
                    print(f"{index:<4} | {product_id:<6} | {product_name:<25} | {quantity:<4} | {price:12,.0f}đ | {subtotal:12,.0f}đ")
                
                print("-" * 80)
                print(f"=> Tong so luong san pham trong gio: {total_quantity}")
                print(f"=> TONG TIEN THANH TOAN: {total_price:,.0f}đ")
        case 2:
            c_id = input('Nhập mã sản phẩm mới: ').strip().upper()
            
            exit_cart = None
            for cart in cart_items:
                if cart['id'] ==  c_id:
                    exit_cart = cart
                    break
                
            if exit_cart:
                print('Mã sản phẩm đã tồn tại trên hệ thống !!')
                
                try:
                    quantity_add = int(input('Sản phẩm đã tồn tại. Nhập số lượng muốn cộng dồn: '))
                    if quantity_add <= 0:
                        print('Lỗi! Số lượng phải > 0')
                    else:
                        exit_cart['number'] += quantity_add
                        print('Đã cộng dồn số lượng thành công')
                except ValueError:
                    print('Lỗi. Số lượng phải là ký tự số !!')
            else:
                c_name = input('Nhập tên sản phẩm: ').strip()
                try:
                    c_price = int(input('Nhập giá sản phẩm: '))
                    c_number = int(input('Nhập số lượng: '))
                    if c_price <=0 or c_number <= 0:
                        print('Lỗi !!. Giá bán or Số lượng phải lớn hơn 0')
                    else:
                        new_cart_items = {
                        'id': c_id,
                        'name': c_name,
                        'number': c_number,
                        'price': c_price
                        }
                    
                        cart_items.append(new_cart_items)
                        print('Đã thêm sản phẩm thành công !')
                except ValueError:
                    print('Lỗi: Giá bán và số lượng nhập vào phải là ký tự số!')
        case 3:
            c_id = input('Nhập mã sản phẩm cần cập nhật :').strip().upper()
            found = False
            
            for cart in cart_items:
                if cart['id'] == c_id:
                    found = True
                    print(f'Đã cập nhật sản phẩm: {cart['name']}')
                    
                    new_name = input('Nhập tên sản phẩm mới: ').strip()
                    try:
                        new_price = int(input('Nhập giá sản phẩm mới: '))
                        new_number = int(input('Nhập số lượng sản phẩm mới: '))
                        if new_price <= 0 or new_number <=0:
                            print('Lỗi! Giá sản phẩm và Số lượng sản phẩm phải lớn hơn 0')
                        else:
                            cart['name'] = new_name
                            cart['price'] = new_price
                            cart['number'] = new_number
                            print('Cập nhật thông tin sản phẩm thành công !')
                    except ValueError:
                        print('Lỗi ! Giá nhập mới và số lượng mới phải là ký tự số')
        case 4:
            c_id = input('Nhập tên sản phẩm cần xóa: ').strip().upper()
            found = False
            for cart in cart_items:
                if cart['id'] == c_id:
                    cart_items.remove(cart)
                    print('Xóa sản phẩm thành công !')
                    found = True
                    break
        case 5:
            print('Đã thoát thành công !')
            break               