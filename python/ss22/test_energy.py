```python
class Product:
    def __init__(self, product_id, name, price, quantity_sold, discount):
        self.id = product_id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount
        self.total_```python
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
           f