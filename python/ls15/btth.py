inventory_stock = 100
total_revenue = 0.0

def add_stock(amount):
    global inventory_stock
    if amount <= 0:
        print("Lỗi: Dữ liệu nhập vào phải lớn hơn 0.")
    else:
        inventory_stock += amount
        print(f"Đã nhập thành công {amount} sản phẩm.")
        print(f"Tồn kho hiện tại: {inventory_stock}")

def calculate_final_price(quantity, price):
    subtotal = quantity * price
    discount = 0
    if subtotal >= 1000:
        discount = subtotal * 0.10
    
    amount_after_discount = subtotal - discount
    vat = amount_after_discount * 0.08
    final_total = amount_after_discount + vat
    
    print(f"-> Hóa đơn chi tiết:")
    print(f"Số lượng: {quantity} | Đơn giá: ${float(price)}")
    print(f"Tạm tính: ${subtotal}")
    print(f"Giảm giá (10%): ${discount}")
    print(f"Thuế VAT (8%): ${vat}")
    print(f"Tổng thanh toán: ${final_total}")
    
    return final_total

def process_sale(quantity, price):
    global inventory_stock, total_revenue
    if quantity <= 0 or price <= 0:
        print("Lỗi: Dữ liệu nhập vào phải lớn hơn 0.")
        return

    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")
    else:
        final_total = calculate_final_price(quantity, price)
        inventory_stock -= quantity
        total_revenue += final_total
        print("Đã bán thành công!")

def print_report():
    global inventory_stock, total_revenue
    print("--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue}")

def main():
    while True:
        print("\n========== TECHSTORE MANAGEMENT SYSTEM ==========")
        print("1. Nhập thêm hàng vào kho")
        print("2. Bán hàng (Tính toán hóa đơn)")
        print("3. Xem báo cáo tổng quan")
        print("4. Thoát chương trình")
        print("=================================================")
        
        choice = input("Chọn chức năng (1-4): ")
        
        match choice:
            case '1':
                try:
                    amount = int(input("Nhập số lượng sản phẩm muốn thêm: "))
                    add_stock(amount)
                except ValueError:
                    print("Lỗi: Vui lòng nhập số nguyên.")
            case '2':
                try:
                    qty = int(input("Nhập số lượng mua: "))
                    prc = float(input("Nhập đơn giá ($): "))
                    process_sale(qty, prc)
                except ValueError:
                    print("Lỗi: Dữ liệu nhập vào không hợp lệ.")
            case '3':
                print_report()
            case '4':
                print("Đã thoát chương trình.")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng chọn lại.")