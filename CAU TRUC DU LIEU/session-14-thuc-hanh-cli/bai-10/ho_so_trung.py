"""Phát hiện hồ sơ bồi thường bảo hiểm sức khỏe nộp trùng cho Bảo Việt: bản cũ chậm và bản mới."""
import timeit


def make_claims():
    """Có sẵn. Hồ sơ mẫu: (mã hồ sơ, CCCD, ngày khám, số tiền)."""
    return [("HS0001", "001203004567", "2026-11-02", 1250000), ("HS0002", "079204001234", "2026-11-02", 800000),
            ("HS0003", "001203004567", "2026-11-02", 1250000), ("HS0004", "001203004567", "2026-11-03", 1250000),
            ("HS0005", "079204001234", "2026-11-02", 800000), ("HS0006", "001203004567", "2026-11-02", 1250000)]


def duplicates_slow(claims):
    """Có sẵn. Bản cũ: list (mã hồ sơ trùng, mã hồ sơ gốc) theo thứ tự hồ sơ trùng; hai hồ sơ trùng khi cùng
    CCCD, ngày khám, số tiền; hồ sơ gốc là hồ sơ đầu tiên có cùng bộ ba."""
    result = []
    for j in range(len(claims)):
        for i in range(j):
            if claims[i][1:] == claims[j][1:]:
                result.append((claims[j][0], claims[i][0]))
                break
    return result


def duplicates_fast(claims):
    """Bản mới: cùng kết quả với duplicates_slow, mỗi hồ sơ tra một lần."""
    raise NotImplementedError


def add_claim(claims, text):
    """Thêm hồ sơ từ "CCCD;ngày;số tiền"; trả mã hồ sơ mới (HS và 4 chữ số, tăng dần)."""
    raise NotImplementedError


def workload(n):
    """Có sẵn. n hồ sơ, khoảng một phần mười là hồ sơ trùng."""
    return [("HS%06d" % i, "0012030%05d" % (i % (n - n // 10)), "2026-11-02", 500000) for i in range(n)]


def benchmark(sizes):
    """Mỗi n: (n, ms bản cũ, ms bản mới)."""
    raise NotImplementedError
