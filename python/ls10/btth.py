cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print('-------------------------------------------')
    print('     SHOPPE CART MANAGEMENT SYSTEM')
    print('-------------------------------------------')
    print('1. Xem chi tiết giỏ hàng & tính tổng tiền')
    print('2. Thêm sản phẩm mới / Cộng dồn số lượng')
    print('3. Cập nhật số lượng của một sản phẩm')
    print('4. Xóa sản phẩm trong giỏ hàng')
    print('5. Thoát chương trình')
    print('--------------------------------------------')
    
    user_input = input("Mời bạn nhập lựa chọn: ")
    
    if not user_input.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số!")
        continue
        
    choice = int(user_input)
    
    match choice:
        case 1:
            print('---- CHI TIẾT GIỎ HÀNG ----')
            print(f"{'STT':<4} | {'Ma SP':<6} | {'Ten San Pham':<25} | {'SL':<4} | {'Don Gia':<15} | {'Thanh Tien':<15}")
            print("-" * 80)
            total_quantity = 0
            total_price = 0
            
            for index, item in enumerate(cart_items, start=1):
                product_id = item[0]
                product_name = item[1]
                quantity = item[2]
                price = item[3]
                subtotal = quantity * price
                
                total_quantity += quantity
                total_price += subtotal
                
                print(f"{index:<4} | {product_id:<6} | {product_name:<25} | {quantity:<4} | {price:12,.0f}đ | {subtotal:12,.0f}đ")
                
            print("-" * 80)
            print(f"=> Tong so luong san pham trong gio: {total_quantity}")
            print(f"=> TONG TIEN THANH TOAN: {total_price:,.0f}đ")
            
        case 2:
            product_id = input('Nhập mã sản phẩm: ')
            product_name = input('Nhập tên sản phẩm: ')
            
            input_quantity = input('Nhập số lượng: ')
            input_price = input('Nhập giá sản phẩm: ')
            
            if not input_quantity.lstrip('-').isdigit() or not input_price.lstrip('-').replace('.', '', 1).isdigit():
                print('Loi: Số lượng và đơn giá phải là hợp lệ!!!!')
                continue
            
            quantity = int(input_quantity)
            price = float(input_price)
            
            if quantity <= 0 or price < 0:
                print('Lỗi. Số lượng phải lớn hơn 0 và không được là số âm !!!')
                continue
            
            is_found = False
            for item in cart_items:
                if item[0] == product_id:
                    item[2] += quantity
                    is_found = True
                    break
            
            if not is_found:
                cart_items.append([product_id, product_name, quantity, price])
                
        case 3:
            product_id = input("\nNhap ma san pham can cap nhat: ")
            
            input_new_quantity = input("Nhap so luong moi: ")
            
            if not input_new_quantity.lstrip('-').isdigit():
                print("Loi: So luong phai la so hop le!")
                continue
                
            new_quantity = int(input_new_quantity)
            
            if new_quantity <= 0:
                print("Loi: So luong phai lon hon 0!")
                continue
                
            is_found = False
            for item in cart_items:
                if item[0] == product_id:
                    item[2] = new_quantity
                    is_found = True
                    break
                    
            if not is_found:
                print("Ma san pham khong ton tai trong gio hang.")
                
        case 4:
            product_id = input("\nNhap ma san pham can xoa: ")
            is_found = False
            
            for i, item in enumerate(cart_items):
                if item[0] == product_id:
                    cart_items.pop(i)
                    is_found = True
                    break
                    
            if not is_found:
                print("Ma san pham khong ton tai trong gio hang.")

        case 5:
            print('Da thoat thanh cong !!')
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 5!")