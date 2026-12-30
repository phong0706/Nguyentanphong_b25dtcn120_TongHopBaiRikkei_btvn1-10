"""Tìm kiếm nhị phân viết bằng đệ quy cho thư viện tra cứu của GHN: bản dùng chỉ số và bản dùng lát cắt."""


def search_rec(codes, code, lo=0, hi=None):
    """Vị trí của code trong codes[lo..hi] (đã xếp tăng dần, gồm hai đầu) hoặc None; đệ quy, không cắt list."""
    raise NotImplementedError


def search_rec_count(codes, code, lo=0, hi=None):
    """(vị trí hoặc None, số lần gọi hàm kể cả lần đầu) của tìm nhị phân đệ quy theo chỉ số."""
    raise NotImplementedError


def search_slice(codes, code):
    """Vị trí của code trong codes (đã xếp tăng dần) hoặc None; đệ quy trên lát cắt, cộng bù vị trí bên phải."""
    raise NotImplementedError


def max_calls(n):
    """Số lần gọi nhiều nhất của search_rec_count trên list n phần tử (kể cả lần gặp đoạn rỗng)."""
    raise NotImplementedError


if __name__ == "__main__":
    codes = ["GH10021", "GH10047", "GH10052", "GH10088", "GH10113", "GH10160", "GH10194", "GH10230"]
    for code in ["GH10230", "GH10021", "GH10100"]:
        print(code, "|", search_rec(codes, code), search_slice(codes, code), search_rec_count(codes, code))
    print("Gọi nhiều nhất:", [max_calls(n) for n in (0, 1, 8, 1000, 1000000)])
    big = ["GH%07d" % k for k in range(1000000)]
    print("1.000.000 mã:", search_rec_count(big, "GH0999999"), search_rec_count(big, "GH9999999"))
