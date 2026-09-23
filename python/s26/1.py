```python
import sys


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
        if self.total_revenue < 5000000:
            self.revenue_type = "Thấp"
        elif self.total_revenue < 20000000:
            self.revenue_type = "Trung bình"
        elif self.total_revenue < 50000000:
            self.revenue_type = "Khá"
        else:
            self.revenue_type = "Cao"


class ProductManager:

    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        print("Thêm sản phẩm thành công.")

    def show_all(self):
        if not self.products:
            print("Danh sách sản phẩm đang rỗng!")
            return
        self._print_table(self.products)

    def update_product(self, product_id, price, quantity_sold, discount):
        product = self._find_by_id(product_id)
        if not product:
            print("Không tìm thấy sản phẩm cần cập nhật!")
            return
        product.price = price
        product.quantity_sold = quantity_sold
        product.discount = discount
        product.calculate_revenue()
        product.classify_revenue()
        print("Cập nhật sản phẩm thành công!")

    def delete_product(self, product_id):
        product = self._find_by_id(product_id)
        if not product:
            print("Không tìm thấy sản phẩm cần xóa!")
            return

        confirm = (
            input("Bạn có chắc muốn xóa sản phẩm này không? (Y/N): ")
            .strip()
            .lower()
        )
        if confirm == "y":
            self.products.remove(product)
            print("Xóa sản phẩm thành công!")
        elif confirm == "n":
            print("Đã hủy thao tác xóa!")
        else:
            print("Lựa chọn không hợp lệ")

    def search_product(self, keyword):
        keyword = keyword.lower()
        results = [
            p for p in self.products if keyword in p.name.lower() or keyword in p.id.lower()
        ]
        if not results:
            print("Không tìm thấy sản phẩm phù hợp!")
            return
        self._print_table(results)

    def statistics(self):
        if not self.products:
            print("Chưa có dữ liệu để thống kê!")
            return

        categories = ["Thấp", "Trung bình", "Khá", "Cao"]
        counts = {cat: 0 for cat in categories}
        for p in self.products:
            if p.revenue_type in counts:
                counts[p.revenue_type] += 1

        print("-" * 40)
        print(f"{'Phân loại doanh thu':<25} | {'Số lượng sản phẩm':<15}")
        print("-" * 40)
        for cat in categories:
            print(f"{cat:<25} | {counts[cat]:<15}")
        print("-" * 40)

    def _find_by_id(self, product_id):
        for p in self.products:
            if p.id.lower() == product_id.lower():
                return p
        return None

    def _print_table(self, product_list):
        print("-" * 115)
        print(
            f"{'Mã SP':<10} | {'Tên sản phẩm':<25} | {'Giá bán':<12} | {'SL bán':<8} | {'Giảm giá':<12} | {'Tổng doanh thu':<18} | {'Phân loại':<12}"
        )
        print("-" * 115)
        for p in product_list:
            print(
                f"{p.id:<10} | {p.name:<25} | {p.price:<12,.0f} | {p.quantity_sold:<8} | {p.discount:<12,.0f} | {p.total_revenue:<18,.0f} | {p.revenue_type:<12}"
            )
        print("-" * 115)


def get_non_empty_string(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Giá trị nhập vào không được để trống!")


def get_float(prompt, min_val=0.0):
    while True:
        try:
            value = float(input(prompt).strip())
            if value >= min_val:
                return value
            print(f"Giá trị phải lớn hơn hoặc bằng {min_val}!")
        except ValueError:
            print("Vui lòng nhập một số hợp lệ!")


def get_integer(prompt, min_val=0, max_val=10000):
    while True:
        try:
            value = int(input(prompt).strip())
            if min_val <= value <= max_val:
                return value
            print(f"Giá trị phải nằm trong khoảng từ {min_val} đến {max_val}!")
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ!")


def display_menu():
    print("\n================ MENU ================")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật sản phẩm")
    print("4. Xóa sản phẩm")
    print("5. Tìm kiếm sản phẩm")
    print("6. Thống kê doanh thu")
    print("7. Thoát")
    print("=====================================")


def main():
    manager = ProductManager()

    mock_products = [
        Product("SP001", "Laptop Dell", 15000000, 3, 2000000),
        Product("SP002", "Chuột Logitech", 350000, 20, 500000),
        Product("SP003", "Bàn phím cơ AKKO", 1200000, 10, 1000000),
        Product("SP004", "Màn hình Samsung", 4500000, 5, 0),
        Product("SP005", "Tai nghe Sony", 2500000, 1, 0),
    ]
    for p in mock_products:
        manager.products.append(p)

    while True:
        display_menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()

        if choice == "1":
            manager.show_all()

        elif choice == "2":
            while True:
                product_id = get_non_empty_string("Nhập mã sản phẩm: ")
                if manager._find_by_id(product_id):
                    print("Mã sản phẩm đã tồn tại! Vui lòng nhập lại.")
                else:
                    break
            name = get_non_empty_string("Nhập tên sản phẩm: ")
            price = get_float("Nhập giá bán: ")
            quantity_sold = get_integer("Nhập số lượng đã bán: ")
            discount = get_float("Nhập giảm giá: ")

            new_product = Product(product_id, name, price, quantity_sold, discount)
            manager.add_product(new_product)

        elif choice == "3":
            product_id = get_non_empty_string("Nhập mã sản phẩm cần cập nhật: ")
            product = manager._find_by_id(product_id)
            if not product:
                print("Không tìm thấy sản phẩm cần cập nhật!")
            else:
                price = get_float("Nhập giá bán mới: ")
                quantity_sold = get_integer("Nhập số lượng đã bán mới: ")
                discount = get_float("Nhập giảm giá mới: ")
                manager.update_product(product_id, price, quantity_sold, discount)

        elif choice == "4":
            product_id = get_non_empty_string("Nhập mã sản phẩm cần xóa: ")
            manager.delete_product(product_id)

        elif choice == "5":
            keyword = get_non_empty_string("Nhập từ khóa tìm kiếm: ")
            manager.search_product(keyword)

        elif choice == "6":
            manager.statistics()

        elif choice == "7":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý sản phẩm!")
            sys.exit()

        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn lại từ 1 đến 7.")


if __name__ == "__main__":
    main()
```