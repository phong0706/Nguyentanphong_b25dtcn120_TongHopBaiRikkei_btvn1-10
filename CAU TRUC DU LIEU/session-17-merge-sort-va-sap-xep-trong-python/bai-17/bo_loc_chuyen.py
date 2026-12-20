"""Bộ lọc "Sắp xếp theo" nhiều tiêu chí cho màn hình tìm chuyến FUTA."""

# tên tiêu chí -> (trường, xếp giảm dần?)
CRITERIA = {"giá tăng": ("price", False), "giá giảm": ("price", True), "giờ sớm": ("time", False),
            "giờ muộn": ("time", True), "đánh giá cao": ("rating", True), "nhiều ghế trống": ("seats", True)}
FIELDS = ("code", "time", "price", "rating", "seats")


def normalize(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ thường."""
    return text.strip().lower()


def check_criteria(criteria):
    """Chuẩn hóa list tiêu chí, bỏ tiêu chí lặp (giữ lần đầu); trả list tên chuẩn hóa hoặc chuỗi thông báo lỗi đầu tiên."""
    raise NotImplementedError


def sort_trips(trips, criteria):
    """Trả (list mã chuyến đã xếp, list dòng "Bỏ qua ...") hoặc chuỗi thông báo lỗi tiêu chí."""
    raise NotImplementedError


if __name__ == "__main__":
    trips = [{"code": "FT105", "time": "13:00", "price": 290, "rating": 4.6, "seats": 5},
             {"code": "FT101", "time": "05:30", "price": 250, "rating": 4.8, "seats": 12},
             {"code": "FT108", "time": "06:30", "price": 290, "rating": 4.9, "seats": 12},
             {"code": "FT103", "time": "09:15", "price": 250, "rating": 4.6, "seats": 0},
             {"code": "FT102", "time": "07:00", "price": 310, "rating": 4.8, "seats": 20},
             {"code": "FT110", "time": "10:00", "price": 250, "rating": 4.8, "seats": 12},
             {"code": "FT112", "time": "22:00", "price": 275}]
    for criteria in (["giá tăng", "giờ muộn"], [" Đánh giá cao", "giá tăng"], ["nhiều ghế trống"], []):
        print(criteria, "->", sort_trips(trips, criteria))
    print(sort_trips(trips, ["giá tăng", "giá giảm"]), "|", sort_trips(trips, ["rẻ"]))
