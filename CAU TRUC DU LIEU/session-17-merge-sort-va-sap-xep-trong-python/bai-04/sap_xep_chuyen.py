def by_price(trips):
    # List: giá tăng dần, cùng giá thì giờ khởi hành sớm trước.
    trips.sort(key=lambda t: t[2])
    return trips


def by_rating(trips):
    # List mới: điểm đánh giá giảm dần, cùng điểm thì giá thấp trước.
    return sorted(trips, key=lambda t: (t[3], t[2]), reverse=True)


def codes(trips):
    """Có sẵn. Dòng hiển thị: mã chuyến nối bằng dấu phẩy."""
    return ", ".join(t[0] for t in trips)


if __name__ == "__main__":
    # (mã chuyến, giờ khởi hành, giá nghìn đồng, điểm đánh giá), theo thứ tự mở bán
    trips = [("FT105", "13:00", 290, 4.6), ("FT103", "09:15", 250, 4.6), ("FT102", "07:00", 310, 4.8),
             ("FT108", "06:30", 290, 4.9), ("FT101", "05:30", 250, 4.8), ("FT110", "10:00", 275, 4.6)]
    print("Giá thấp đến cao:", codes(by_price(trips)))
    print("Đánh giá cao nhất:", codes(by_rating(trips)))
    print("Thứ tự mở bán:", codes(trips))
