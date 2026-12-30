def normalize(code):
    # Bỏ khoảng trắng hai đầu, đổi sang chữ hoa.
    return code.strip().upper()


def find_duplicate(codes):
    # Duyệt một lượt, nhớ các mã đã gặp trong từ điển seen.
    # Trả (vị trí lần đầu, vị trí lần lặp lại) hoặc None.
    seen = {}
    for j in range(len(codes)):
        if codes[j] in seen:
            return j, seen[codes[j]]
        seen[normalize(codes[j])] = j
    return None


def report(codes):
    # Dòng cảnh báo cho nhân viên nhập liệu.
    duplicate = find_duplicate(codes)
    if duplicate is None:
        return f"{len(codes)} mã, không trùng"
    first, again = duplicate
    return f"Dòng {again + 1} trùng dòng {first + 1}: {normalize(codes[again])}"


if __name__ == "__main__":
    print(report(["IV2051", "IV3310", "IV2051", "IV4102"]))
    print(report(["IV2051", "IV3310", " iv3310", "IV4102", "iv2051 "]))
    print(report(["IV2051", "IV3310", "IV4102"]))
    print(report([]))
