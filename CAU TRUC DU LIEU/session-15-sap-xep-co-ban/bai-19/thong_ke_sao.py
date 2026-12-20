"""Thống kê và sắp xếp hàng trăm nghìn lượt chấm sao trên Lazada."""


def is_valid(value):
    """Có sẵn. Hợp lệ khi đúng kiểu int (không phải bool) và từ 1 đến 5."""
    return type(value) is int and 1 <= value <= 5


def invalid_entries(ratings):
    """Dòng "Vị trí k: <giá trị> không hợp lệ" cho từng giá trị sai, theo thứ tự."""
    raise NotImplementedError



def sort_ratings(ratings):
    """List mới gồm các lượt hợp lệ, tăng dần; không sửa ratings. Phải chạy nhanh với hàng trăm nghìn lượt."""
    raise NotImplementedError


def median_rating(ratings):
    """Lượt ở vị trí (m - 1) // 2 của list hợp lệ đã xếp (m lượt hợp lệ); không có thì "Chưa có đánh giá"."""
    raise NotImplementedError


def histogram(ratings):
    """Năm dòng "5 sao: 3 (37.5%)" từ 5 sao xuống 1 sao, phần trăm trên số lượt hợp lệ, một chữ số thập phân."""
    raise NotImplementedError


if __name__ == "__main__":
    ratings = [5, 4, 5, 3, 6, 5, 1, "5", 4, True, 5, 2]
    print(sort_ratings(ratings))
    print(invalid_entries(ratings))
    print("Trung vị:", median_rating(ratings))
    print("\n".join(histogram(ratings)))
    print("Trung vị khi chưa có:", median_rating([0, 7]), "|", histogram([])[0])
