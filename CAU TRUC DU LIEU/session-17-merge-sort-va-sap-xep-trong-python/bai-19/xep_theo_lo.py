"""Xếp vé theo lô trên máy bán vé ít bộ nhớ của FUTA: xếp từng lô rồi trộn các lô."""


def merge_by(left, right, key):
    """Có sẵn. Trộn hai list đã xếp theo key; bằng nhau thì left trước; trả list mới."""
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def split_batches(items, size):
    """Chia items thành các lô liên tiếp, mỗi lô tối đa size phần tử, mỗi lô đã xếp theo key giá (phần tử thứ hai)."""
    raise NotImplementedError


def merge_batches(batches):
    """Trộn các lô đã xếp theo vòng (cặp kề nhau); trả (list mới đã xếp, số lần trộn, số vòng trộn)."""
    raise NotImplementedError


def sort_tickets(tickets, size):
    """Xếp vé (mã, giá) theo giá tăng, cùng giá giữ thứ tự vào; trả (list mới, dòng báo cáo) hoặc chuỗi lỗi."""
    raise NotImplementedError


if __name__ == "__main__":
    tickets = [("V01", 290), ("V02", 250), ("V03", 310), ("V04", 250), ("V05", 275),
               ("V06", 330), ("V07", 265), ("V08", 250), ("V09", 290)]
    ranked, line = sort_tickets(tickets, 2)
    print(line)
    print(", ".join(code for code, price in ranked))
    print(sort_tickets(tickets, 100)[1], "|", sort_tickets(tickets, 1)[1])
    print(sort_tickets([], 4), "|", sort_tickets(tickets, 0))
