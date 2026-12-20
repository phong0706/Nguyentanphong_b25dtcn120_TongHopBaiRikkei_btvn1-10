"""Bộ lọc sắp xếp nhiều tiêu chí trên trang tìm kiếm Lazada."""

CRITERIA = {"giá tăng": ("price", 1), "giá giảm": ("price", -1),
            "đánh giá giảm": ("rating", -1), "bán chạy": ("sold", -1)}
FIELDS = ("code", "price", "rating", "sold")


def check_criteria(criteria):
    """Trả về (list tiêu chí đã bỏ trùng, giữ thứ tự, chuẩn hóa chữ thường; dòng lỗi hoặc None)."""
    raise NotImplementedError



def sort_products(products, criteria):
    """List dòng kết quả: mã sản phẩm theo thứ tự lọc, rồi các dòng "Bỏ qua ..."; tiêu chí sai thì một dòng lỗi."""
    raise NotImplementedError


if __name__ == "__main__":
    products = [
        {"code": "SP301", "price": 199, "rating": 4.5, "sold": 120},
        {"code": "SP302", "price": 149, "rating": 4.8, "sold": 80},
        {"code": "SP303", "price": 199, "rating": 4.9, "sold": 45},
        {"code": "SP304", "price": 149, "rating": 4.8, "sold": 300},
        {"code": "SP305", "price": 99, "rating": 4.1},
        {"code": "SP306", "price": 199, "rating": 4.5, "sold": 120},
    ]
    print(sort_products(products, ["giá tăng", "đánh giá giảm"]))
    print(sort_products(products, ["Bán chạy ", "giá tăng", "bán chạy"]))
    print(sort_products(products, []))
    print(sort_products(products, ["giá tăng", "mới nhất"]))
