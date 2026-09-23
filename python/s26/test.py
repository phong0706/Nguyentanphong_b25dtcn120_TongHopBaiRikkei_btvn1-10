# -*- coding: utf-8 -*-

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


```    def calculate_revenue(self):
        """Tính và cập nhật total_revenue. Tổng doanh thu = Giá bán * Số lượng bán - Giảm giá.
        Nếu tổng doanh thu nhỏ hơn 0 thì tổng doanh thu được tính là 0.
        """
        revenue = self.price * self.quantity_sold - self.discount
        self.total_revenue = max(0.0, float(revenue))

    def classify_revenue(self):
        """Phân loại và cập nhật revenue_type dựa trên total_revenue."""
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
        """Thêm sản phẩm vào danh sách."""
        self.products.append(product)

    def show_all(self):
        """Hiển thị toàn bộ danh sách sản phẩm dưới dạng bảng."""
        if not self.products:
            print("\nDanh sách sản phẩm đang rỗng!")
            return
        
        self.print_product_table(self.products)

    def update_product(self, product_id, price, quantity_sold, discount):
        """Cập nhật thông tin sản phẩm và tự động tính toán lại doanh thu/phân loại."""
        for p in self.products:
            if p.id == product_id:
                p.price = price
                p.quantity_sold = quantity_sold
                p.discount = discount
                p.calculate_revenue()
                p.classify_revenue()
                return True
        return False

    def delete_product(self, product_id):
        """Xóa sản phẩm theo mã ID. Trả về True nếu xóa thành công, ngược lại False."""
        for i, p in enumerate(self.products):
            if p.id == product_id:
                self.products.pop(i)
                return True
        return False

    def search_product(self, keyword):
        """Tìm kiếm sản phẩm theo tên (tìm gần đúng, không phân biệt hoa thường)."""
        keyword_lower = keyword.lower()
        results = []
        for p in self.products:
            if keyword_lower in p.name.lower():
                results.append(p)
        return results

    def statistics(self):
        """Thống kê số lượng sản phẩm theo từng nhóm doanh thu."""
        if not self.products:
            print("\nChưa có dữ liệu để thống kê!")
            return

        counts = {"Thấp": 0, "Trung bình": 0, "Khá": 0, "Cao": 0}
        for p in self.products:
            if p.revenue_type in counts:
                counts[p.revenue_type] += 1

        print("\n" + "=" * 41)
        print(f"| {'Phân loại doanh thu':<22} | {'Số lượng':>12} |")
        print("-" * 41)
        for cat in ["Thấp", "Trung bình", "Khá", "Cao"]:
            print(f"| {cat:<22} | {counts[cat]:>12} |")
        print("=" * 41)

    @staticmethod
    def format_number(val):
        """Định dạng số hiển thị đẹp mắt (ngăn cách hàng nghìn)."""
        if val % 1 == 0:
            return f"{int(val):,}"
        return f"{val:,.2f}"

    def print_product_table(self, product_list):
        """Hàm hỗ trợ in danh sách sản phẩm dạng bảng đẹp mắt."""
        print("\n" + "=" * 105)
        print(f"| {'Mã SP':<8} | {'Tên sản phẩm':<22} | {'Giá bán':>12} | {'SL bán':>7} | {'Giảm giá':>10} | {'Tổng doanh thu':>15} | {'Phân loại':^12} |")
        print("-" * 105)
        for p in product_list:
            p_price = self.format_number(p.price)
            p_discount = self.format_number(p.discount)
            p_rev = self.format_number(p.total_revenue)
            print(f"| {p.id:<8} | {p.name:<22} | {p_price:>12} | {p.quantity_sold:>7} | {p_discount:>10} | {p_rev:>15} | {p.revenue_type:^12} |")
        print("=" * 105)


def get_non_empty_string(prompt, error_msg="Giá trị nhập vào không được để trống!"):
    """Yêu cầu nhập chuỗi ký tự không rỗng."""
    while True:
        value = input(prompt).strip()
        if not value:
            print(f"Lỗi: {error_msg}")
            continue
        return value


def get_valid_float(prompt, min_value=0.0):
    """Yêu cầu nhập số thực hợp lệ lớn hơn hoặc bằng min_value."""
    while True:
        try:
            value = float(input(prompt))
            if value < min_value:
                print(f"Lỗi: Giá trị phải lớn hơn hoặc bằng {min_value:,.0f}!")
                continue
            return value
        except ValueError:
            print("Lỗi: Vui lòng nhập số hợp lệ!")


def get_valid_int(prompt, min_value=0, max_value=10000):
    """Yêu cầu nhập số nguyên trong khoảng xác định."""
    while True:
        try:
            value = int(input(prompt))
            if value < min_value or (max_value is not None and value > max_value):
                print(f"Lỗi: Số lượng phải là số nguyên từ {min_value} đến {max_value}!")
                continue
            return value
        except ValueError:
            print("Lỗi: Vui lòng nhập số nguyên hợp lệ!")


def input_new_product_id(manager):
    """Yêu cầu nhập mã sản phẩm mới, kiểm tra trùng lặp."""
    while True:
        product_id = get_non_empty_string("Nhập mã sản phẩm: ", "Mã sản phẩm không được rỗng!")
        is_duplicate = False
        for p in manager.products:
            if p.id == product_id:
                is_duplicate = True
                break
        if is_duplicate:
            print("Lỗi: Mã sản phẩm này đã tồn tại! Vui lòng nhập mã khác.")
            continue
        return product_id


def handle_update_product(manager):
    """Xử lý chức năng cập nhật thông tin sản phẩm."""
    product_id = get_non_empty_string("Nhập mã sản phẩm cần cập nhật: ", "Mã sản phẩm không được rỗng!")
    found = False
    for p in manager.products:
        if p.id == product_id:
            found = True
            break
    if not found:
        print("Không tìm thấy sản phẩm cần cập nhật!")
        return

    price = get_valid_float("Nhập giá bán mới: ")
    quantity_sold = get_valid_int("Nhập số lượng đã bán mới (0-10000): ", 0, 10000)
    discount = get_valid_float("Nhập giảm giá mới: ")

    manager.update_product(product_id, price, quantity_sold, discount)
    print("Cập nhật sản phẩm thành công!")


def handle_delete_product(manager):
    """Xử lý chức năng xóa sản phẩm."""
    product_id = get_non_empty_string("Nhập mã sản phẩm cần xóa: ", "Mã sản phẩm không được rỗng!")
    found = False
    for p in manager.products:
        if p.id == product_id:
            found = True
            break
    if not found:
        print("Không tìm thấy sản phẩm cần xóa!")
        return

    confirm = input("Bạn có chắc muốn xóa sản phẩm này không? (Y/N): ").strip()
    if confirm.lower() == 'y':
        manager.delete_product(product_id)
        print("Xóa sản phẩm thành công!")
    elif confirm.lower() == 'n':
        print("Đã hủy thao tác xóa!")
    else:
        print("Lựa chọn không hợp lệ!")


def handle_search_product(manager):
    """Xử lý chức năng tìm kiếm sản phẩm."""
    keyword = get_non_empty_string("Nhập từ khóa tìm kiếm theo tên: ", "Từ khóa không được rỗng!")
    results = manager.search_product(keyword)
    if not results:
        print("Không tìm thấy sản phẩm phù hợp!")
    else:
        print(f"\nTìm thấy {len(results)} sản phẩm phù hợp:")
        manager.print_product_table(results)


def display_menu():
    """Hiển thị menu chức năng của chương trình."""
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
    
    # Thêm dữ liệu mẫu ban đầu để kiểm thử theo yêu cầu của đề bài
    sample_products = [
        Product("SP001", "Laptop Dell", 15000000.0, 3, 2000000.0),
        Product("SP002", "Chuột Logitech", 350000.0, 20, 500000.0),
        Product("SP003", "Bàn phím cơ AKKO", 1200000.0, 10, 1000000.0),
        Product("SP004", "Màn hình Samsung", 4500000.0, 5, 0.0),
        Product("SP005", "Tai nghe Sony", 2500000.0, 1, 0.0)
    ]
    for p in sample_products:
        manager.add_product(p)
        
    while True:
        display_menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()
        
        if choice == '1':
            manager.show_all()
        elif choice == '2':
            print("\n--- THÊM SẢN PHẨM MỚI ---")
            product_id = input_new_product_id(manager)
            name = get_non_empty_string("Nhập tên sản phẩm: ", "Tên sản phẩm không được rỗng!")
            price = get_valid_float("Nhập giá bán: ")
            quantity_sold = get_valid_int("Nhập số lượng đã bán (0-10,000): ", 0, 10000)
            discount = get_valid_float("Nhập giảm giá: ")
            
            new_p = Product(product_id, name, price, quantity_sold, discount)
            manager.add_product(new_p)
            print("Thêm sản phẩm thành công.")
        elif choice == '3':
            print("\n--- CẬP NHẬT SẢN PHẨM ---")
            handle_update_product(manager)
        elif choice == '4':
            print("\n--- XÓA SẢN PHẨM ---")
            handle_delete_product(manager)
        elif choice == '5':
            print("\n--- TÌM KIẾM SẢN PHẨM ---")
            handle_search_product(manager)
        elif choice == '6':
            print("\n--- THỐNG KÊ DOANH THU ---")
            manager.statistics()
        elif choice == '7':
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý sản phẩm!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng thử lại!")


if __name__ == "__main__":
    main()