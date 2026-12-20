"""Đếm số chuyến của từng tài xế Xanh SM từ nhật ký cuối ngày để tính thưởng."""


def normalize(code):
    """Có sẵn. Mã tài xế chuẩn: bỏ khoảng trắng hai đầu, chữ in hoa."""
    return code.strip().upper()


def count_trips(log):
    # Trả dict mã tài xế (đã chuẩn hóa) -> số chuyến, theo thứ tự tài xế xuất hiện lần đầu.
    counts = {}
    for code in log:
        if code in list(counts):
            counts[code] = counts[code] + 1
        else:
            counts[code] = counts.get(code, 1) + 1
    return counts


def drivers_reaching(counts, target):
    # Danh sách tài xế có ít nhất target chuyến, theo thứ tự trong counts.
    return [code for code in counts if counts[code] >= target]


if __name__ == "__main__":
    log = ["TX1001", "TX1002", "tx1001 ", "TX1003", "TX1001", " TX1002", "TX1004", "TX1001"]
    counts = count_trips(log)
    print("Số chuyến:", counts)
    print("Đạt thưởng (từ 2 chuyến):", drivers_reaching(counts, 2))
    big_log = ["TX%05d" % (i % 40000) for i in range(200000)]
    big = count_trips(big_log)
    print("Nhật ký lớn:", len(big_log), "dòng,", len(big), "tài xế, TX00007 chạy", big["TX00007"], "chuyến")
