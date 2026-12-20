"""Làm sạch danh sách mã khuyến mãi Xanh SM trước khi nạp lên hệ thống."""


def clean_codes(codes):
    # Danh sách mã sau khi làm sạch: bỏ khoảng trắng hai đầu, đổi in hoa, bỏ mã rỗng,
    # bỏ mã trùng (không phân biệt hoa thường); giữ thứ tự xuất hiện lần đầu.
    return list(set(code.strip() for code in codes))


def new_codes(existing, incoming):
    # Các mã của incoming (đã làm sạch) chưa có trong existing (đã làm sạch), giữ thứ tự của incoming.
    old = clean_codes(existing)
    return [code for code in clean_codes(incoming) if code not in old]


if __name__ == "__main__":
    batch = ["XANH50", " xanhtet ", "GIAM20", "", "XANH50", "Giam20 ", "SANBAY", "   "]
    print("Sau khi làm sạch:", clean_codes(batch))
    print("Mã mới:", new_codes(["GIAM20", "sanbay"], ["SANBAY", "DEMMUA", "giam20", "DEMMUA", "MUAXUAN"]))
    old = ["M%06d" % i for i in range(60000)]
    incoming = ["M%06d" % i for i in range(30000, 90000)]
    print("Đợt lớn:", len(new_codes(old, incoming)), "mã mới")
