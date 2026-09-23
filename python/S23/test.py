```python
class Product:
    def __init__(self, product_id, name, price, quantity_sold, discount):
        self.id = product_id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount
        self.total_revenue = 0.0
        self.revenue_type = ""
        self.calculate_revenue()
        self.classify_revenue()

    def calculate_revenue(self):
        revenue = (self.price * self.quantity_sold) - self.discount
        self.total_revenue = max(0.0, revenue)

    def classify_revenue(self):
        if self.total_revenue < 10000000:
            self.revenue_type = "Thấp"
        elif self.total_revenue < 50000000:
            self.revenue_type = "Trung bình"
        else:
            self.revenue_type = "Cao"


class ProductManager:
    def __init__(self):
        self.products = []

    def display_products(self):
        if not self.products:
            print("Danh sách sản phẩm trống.")
            return
        print(f"{'ID':<10}{'Tên':<20}{'Giá bán':<15}{'Số lượng':<10}{'Giảm giá':<12}{'Doanh thu':<15}{'Phân loại':<15}")
        print("-" * 92)
        for p in self.products:
            print(f"{p.id:<10}{p.name:<20}{p.price:<15,.1f}{p.quantity_sold:<10}{p.discount:<12,.1f}{p.total_revenue:<15,.1f}{p.revenue_type:<15}")

    def add_product(self):
        try:
            product_id = input("Nhập ID sản phẩm: ").strip()
            for p in self.products:
                if p.id == product_id:
                    print("ID sản phẩm đã tồn tại.")
                    return
            name = input("Nhập tên sản phẩm: ").strip()
            price = float(input("Nhập giá bán: "))
            quantity_sold = int(input("Nhập số lượng đã bán: "))
            discount = float(input("Nhập giảm giá: "))
            
            new_product = Product(product_id, name, price, quantity_sold, discount)
            self.products.append(new_product)
            print("Thêm sản phẩm thành công.")
        except ValueError:
            print("Dữ liệu nhập vào không hợp lệ.")

    def update_product(self):
        product_id = input("Nhập ID sản phẩm cần cập nhật: ").strip()
        for p in self.products:
            if p.id == product_id:
                try:
                    p.name = input(f"Nhập tên mới ({p.name}): ") or p.name
                    price_input = input(f"Nhập giá bán mới ({p.price}): ")
                    if price_input:
                        p.price = float(price_input)
                    qty_input = input(f"Nhập số lượng bán mới ({p.quantity_sold}): ")
                    if qty_input:
                        p.quantity_sold = int(qty_input)
                    disc_input = input(f"Nhập giảm giá mới ({p.discount}): ")
                    if disc_input:
                        p.discount = float(disc_input)
                    
                    p.calculate_revenue()
                    p.classify_revenue()
                    print("Cập nhật sản phẩm thành công.")
                    return
                except ValueError:
                    print("Dữ liệu nhập vào không hợp lệ.")
                    return
        print("Không tìm thấy sản phẩm.")

    def delete_product(self):
        product_id = input("Nhập ID sản phẩm cần xóa: ").strip()
        for p in self.products:
            if p.id == product_id:
                self.products.remove(p)
                print("Xóa sản phẩm thành công.")
                return
        print("Không tìm thấy sản phẩm.")

    def search_product(self):
        keyword = input("Nhập ID hoặc tên sản phẩm cần tìm: ").strip().lower()
        results = [p for p in self.products if keyword in p.id.lower() or keyword in p.name.lower()]
        if not results:
            print("Không tìm thấy sản phẩm phù hợp.")
            return
        print(f"{'ID':<10}{'Tên':<20}{'Giá bán':<15}{'Số lượng':<10}{'Giảm giá':<12}{'Doanh thu':<15}{'Phân loại':<15}")
        print("-" * 92)
        for p in results:
            print(f"{p.id:<10}{p.name:<20}{p.price:<15,.1f}{p.quantity_sold:<10}{p.discount:<12,.1f}{p.total_revenue:<15,.1f}{p.revenue_type:<15}")

    def revenue_statistics(self):
        if not self.products:
            print("Chưa có sản phẩm nào để thống kê.")
            return
        total_all = sum(p.total_revenue for p in self.products)
        count_low = sum(1 for p in self.products if p.revenue_type == "Thấp")
        count_mid = sum(1 for p in self.products if p.revenue_type == "Trung bình")
        count_high = sum(1 for p in self.products if p.revenue_type == "Cao")
        
        print(f"Tổng doanh thu hệ thống: {total_all:,.1f}")
        print(f"Số lượng sản phẩm doanh thu Thấp: {count_low}")
        print(f"Số lượng sản phẩm doanh thu Trung bình: {count_mid}")
        print(f"Số lượng sản phẩm doanh thu Cao: {count_high}")


def main():
    manager = ProductManager()
    while True:
        print("\n--- MENU ---")
        print("1 - Hiển thị danh sách sản phẩm")
        print("2 - Thêm sản phẩm mới")
        print("3 - Cập nhật sản phẩm")
        print("4 - Xóa sản phẩm")
        print("5 - Tìm kiếm sản phẩm")
        print("6 - Thống kê doanh thu")
        print("7 - Thoát")
        
        choice = input("Nhập lựa chọn của bạn: ").strip()
        if choice == "1":
            manager.display_products()
        elif choice == "2":
            manager.add_product()
        elif choice == "3":
            manager.update_product()
        elif choice == "4":
            manager.delete_product()
        elif choice == "5":
            manager.search_product()
        elif choice == "6":
            manager.revenue_statistics()
        elif choice == "7":
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng thử lại.")


if __name__ == "__main__":
    main()
```