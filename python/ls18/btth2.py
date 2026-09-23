def hien_thi_danh_sach(orders):
    if not orders:
        print("Danh sach don hang trong.")
        return
    
    print(f"{'Ma DH':<10} | {'Ten Dai Ly':<25} | {'Gia Tri':>15} | {'Trang Thai':<10}")
    print("-" * 70)
    for order in orders:
        print(f"{order['id']:<10} | {order['name']:<25} | {order['price']:>15,} | {order['status']:<10}")

def them_moi_don_hang(orders):
    while True:
        ma_dh = input("Nhap ma don hang: ").strip()
        if not ma_dh:
            print("Ma don hang khong duoc de trong.")
            continue
        
        trung_ma = False
        for order in orders:
            if order['id'] == ma_dh:
                trung_ma = True
                break
        
        if trung_ma:
            print("ERR-01: Ma don hang da ton tai.")
            return
        break

    while True:
        ten_dl = input("Nhap ten dai ly: ").strip()
        if not ten_dl:
            print("Ten dai ly khong duoc de trong.")
            continue
        break

    while True:
        try:
            gia_tri = int(input("Nhap gia tri don hang: "))
            if gia_tri <= 0:
                print("Gia tri don hang phai lon hon 0.")
                continue
            break
        except ValueError:
            print("Vui long nhap so nguyen hop le.")

    orders.append({
        'id': ma_dh,
        'name': ten_dl,
        'price': gia_tri,
        'status': 'Unpaid'
    })
    print("Them don hang thanh cong.")

def cap_nhat_trang_thai(orders):
    ma_dh = input("Nhap ma don hang can cap nhat: ").strip()
    
    for order in orders:
        if order['id'] == ma_dh:
            if order['status'] == 'Paid':
                print("ERR-04: Don hang da thanh toan tu truoc.")
            else:
                order['status'] = 'Paid'
                print("Cap nhat thanh cong.")
            return
            
    print("ERR-03: Khong tim thay ma don hang.")

def tinh_toan_doanh_thu(orders):
    tong_doanh_thu = 0
    for order in orders:
        if order['status'] == 'Paid':
            tong_doanh_thu += order['price']
            
    phan_tram_chiet_khau = 5 if tong_doanh_thu >= 100000000 else 0
    tien_chiet_khau = int(tong_doanh_thu * (phan_tram_chiet_khau / 100))
    
    return (tong_doanh_thu, phan_tram_chiet_khau, tien_chiet_khau)

def main():
    orders = [
        {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},
        {'id': 'HD02', 'name': 'Tap hoa Minh Thu', 'price': 15000000, 'status': 'Unpaid'}
    ]
    
    while True:
        print("\n--- MENU QUAN LY DON HANG ---")
        print("1. Xem danh sach don hang hien co")
        print("2. Tao moi don hang dai ly")
        print("3. Cap nhat trang thai thanh toan")
        print("4. Tinh tong doanh thu & Chiet khau")
        print("5. Thoat chuong trinh")
        
        try:
            choice = int(input("Moi chon chuc nang (1-5): "))
        except ValueError:
            print("Vui long nhap so nguyen tu 1 den 5.")
            continue
            
        if choice == 1:
            hien_thi_danh_sach(orders)
        elif choice == 2:
            them_moi_don_hang(orders)
        elif choice == 3:
            cap_nhat_trang_thai(orders)
        elif choice == 4:
            doanh_thu, ty_le, chiet_khau = tinh_toan_doanh_thu(orders)
            print("\n--- BAO CAO TAI CHINH DOANH NGHIEP ---")
            print(f"+ Tong doanh thu thuc te (Da thanh toan): {doanh_thu:,} VND")
            print(f"+ Ty le chiet khau ap dung: {ty_le}%")
            print(f"+ So tien chiet khau dai ly nhan lai: {chiet_khau:,} VND")
        elif choice == 5:
            print("Cam on ban da su dung phan mem!")
            print("[Chuong trinh ket thuc]")
            break
        else:
            print("Lua chon khong hop le.")
    main()