def check_ranking(ranking):
    # Kiểm tra bảng (giờ, giá, mã) theo quy tắc giá tăng, cùng giá giờ sớm trước; trả thông báo.
    for k in range(len(ranking)):
        a, b = ranking[k], ranking[k + 1]
        if a[1] >= b[1]:
            return "Sai ở vị trí %d: %s đứng trước %s" % (k + 1, a[2], b[2])
    return "Đúng thứ tự"


if __name__ == "__main__":
    # (giờ khởi hành, giá nghìn đồng, mã chuyến): bảng do các máy chủ khác nhau trả về
    dung = [("05:30", 250, "FT101"), ("09:15", 250, "FT103"), ("10:00", 275, "FT110"), ("06:30", 290, "FT108")]
    sai_gio = [("09:15", 250, "FT103"), ("05:30", 250, "FT101"), ("10:00", 275, "FT110")]
    sai_gia = [("05:30", 250, "FT101"), ("06:30", 290, "FT108"), ("10:00", 275, "FT110")]
    print("Máy chủ A:", check_ranking(dung))
    print("Máy chủ B:", check_ranking(sai_gio))
    print("Máy chủ C:", check_ranking(sai_gia))
    print("Tuyến một chuyến:", check_ranking([("07:00", 310, "FT102")]))
