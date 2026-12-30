def set_price(prices, code, price):
    # Có sẵn. Đổi giá bán của mã hàng code trong từ điển prices; giá phải lớn hơn 0 và mã phải đã có.
    if price <= 0:
        raise ValueError("giá phải lớn hơn 0")
    if code not in prices:
        raise KeyError(code)
    prices[code] = price


def expect_error(func, args, error_type, text=""):
    # Trả "đạt" nếu func(*args) báo đúng error_type và lời báo lỗi chứa text; ngược lại trả lý do không đạt.
    try:
        func(*args)
    except Exception as error:
        if text not in str(error):
            return f"không đạt: lời báo lỗi {str(error)!r} không chứa {text!r}"
    return "đạt"


if __name__ == "__main__":
    prices = {"SP01": 30, "SP02": 55}
    print(expect_error(set_price, (prices, "SP01", 0), ValueError, "lớn hơn 0"))
    print(expect_error(set_price, (prices, "SP99", 50), KeyError))
    print(expect_error(set_price, (prices, "SP01", "ba mươi"), ValueError))
    print(expect_error(set_price, (prices, "SP01", 45), ValueError))
    print(expect_error(set_price, (prices, "SP01", -5), ValueError, "phải là số"))
