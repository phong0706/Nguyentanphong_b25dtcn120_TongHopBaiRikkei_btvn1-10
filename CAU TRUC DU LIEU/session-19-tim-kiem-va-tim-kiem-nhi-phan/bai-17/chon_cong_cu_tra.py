"""Ba cách tra mã vận đơn ở kho GHN (tuần tự, nhị phân, set) và báo cáo chi phí của từng cách."""

METHODS = ("tuần tự", "nhị phân", "tập hợp")


def normalize(code):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ hoa."""
    return code.strip().upper()


def prepare(raw_codes):
    """Chuẩn hóa mã, bỏ mã rỗng và mã trùng; trả (list mã đã xếp tăng dần không trùng, số mã bị bỏ)."""
    raise NotImplementedError


def linear_lookup(codes, code):
    """(True/False, số lần so sánh) khi tìm tuần tự code trong codes."""
    raise NotImplementedError


def binary_lookup(codes, code):
    """(True/False, số lần xét codes[mid]) khi tìm nhị phân code trong codes đã xếp tăng dần."""
    raise NotImplementedError


def run_batch(raw_codes, queries, method):
    """Dòng báo cáo "<cách>: <k>/<q> mã có, <s> bước, bỏ <d> mã trùng hoặc rỗng"; cách sai trả thông báo."""
    raise NotImplementedError


if __name__ == "__main__":
    raw = ["GH10088", "gh10021 ", "GH10230", "GH10047", "GH10088", "", "GH10160", "GH10052"]
    queries = ["GH10021", "GH10230", " gh10052", "GH10100"]
    for method in ["tuần tự", "Nhị phân", "tập hợp", "băm"]:
        print(run_batch(raw, queries, method))
    print(prepare(raw))
