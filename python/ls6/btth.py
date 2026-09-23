laptop = 0
phone = 0
tablet = 0

while True:
    print("\n--- MENU QUẢN LÝ KHO ---")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn: ")
    
    if choice == '1':
        print(f"Laptop ({laptop}): ", end="")
        for _ in range(laptop):
            print("*", end="")
        print()
        
        print(f"Điện thoại ({phone}): ", end="")
        for _ in range(phone):
            print("*", end="")
        print()
        
        print(f"Máy tính bảng ({tablet}): ", end="")
        for _ in range(tablet):
            print("*", end="")
        print()

    elif choice == '2':
        item = input("Chọn mặt hàng muốn nhập (1-Laptop, 2-Phone, 3-Tablet): ")
        if item in ['1', '2', '3']:
            while True:
                quantity = int(input("Nhập số lượng cần thêm: "))
                if quantity >= 0:
                    break
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            
            if item == '1':
                laptop += quantity
            elif item == '2':
                phone += quantity
            elif item == '3':
                tablet += quantity
        else:
            print("Lựa chọn mặt hàng không hợp lệ!")

    elif choice == '3':
        item = input("Chọn mặt hàng muốn xuất (1-Laptop, 2-Phone, 3-Tablet): ")
        if item in ['1', '2', '3']:
            while True:
                quantity = int(input("Nhập số lượng cần xuất: "))
                if quantity >= 0:
                    break
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            
            if item == '1':
                if quantity <= laptop:
                    laptop -= quantity
                else:
                    print("Không đủ hàng")
            elif item == '2':
                if quantity <= phone:
                    phone -= quantity
                else:
                    print("Không đủ hàng")
            elif item == '3':
                if quantity <= tablet:
                    tablet -= quantity
                else:
                    print("Không đủ hàng")
        else:
            print("Lựa chọn mặt hàng không hợp lệ!")

    elif choice == '4':
        if laptop < 10:
            print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {laptop} sản phẩm)")
        if phone < 10:
            print(f"[CẢNH BÁO] Mặt hàng Điện thoại sắp hết (Chỉ còn {phone} sản phẩm)")
        if tablet < 10:
            print(f"[CẢNH BÁO] Mặt hàng Máy tính bảng sắp hết (Chỉ còn {tablet} sản phẩm)")

    elif choice == '5':
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 5!")