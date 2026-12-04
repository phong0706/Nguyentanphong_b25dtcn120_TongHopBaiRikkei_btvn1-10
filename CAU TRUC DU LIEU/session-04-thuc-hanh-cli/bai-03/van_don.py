def make_parcels():
    return [
        {"code": "JT8402193752", "receiver": "Nguyễn Văn An"},
        {"code": "JT1234567897", "receiver": "Trần Thị Bình"},
        {"code": "JT9876543210", "receiver": "Lê Hoàng Cường"},
    ]


def clean(text):
    if text == "":
        return ""
    first_char = text[0]
    if first_char in (" ", "-"):
        return clean(text[1:])
    return first_char.upper() + clean(text[1:])


def luhn_sum(digits, double=False):
    if digits == "":
        return 0
    last_digit = int(digits[-1])
    if double:
        doubled = last_digit * 2
        val = doubled - 9 if doubled > 9 else doubled
    else:
        val = last_digit
    return val + luhn_sum(digits[:-1], not double)


def check_digit(nine_digits):
    cleaned = clean(str(nine_digits))
    if len(cleaned) != 9 or not cleaned.isdigit():
        raise ValueError("Phải nhập đúng 9 chữ số")
    partial_sum = luhn_sum(cleaned, True)
    return (10 - (partial_sum % 10)) % 10


def normalize(raw_code):
    cleaned = clean(raw_code)
    if len(cleaned) != 12 or not cleaned.startswith("JT") or not cleaned[2:].isdigit():
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")
    return cleaned


def is_valid(raw_code):
    try:
        cleaned = normalize(raw_code)
    except ValueError:
        return False
    return luhn_sum(cleaned[2:], False) % 10 == 0


def receive(parcels, raw_code, receiver):
    cleaned_code = normalize(raw_code)
    if luhn_sum(cleaned_code[2:], False) % 10 != 0:
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")
    cleaned_receiver = receiver.strip() if isinstance(receiver, str) else ""
    if not cleaned_receiver:
        raise ValueError("Thiếu tên người nhận")
    for item in parcels:
        if item["code"] == cleaned_code:
            raise ValueError(f"Mã {cleaned_code} đã nhận trước đó")
    new_parcel = {"code": cleaned_code, "receiver": cleaned_receiver}
    parcels.append(new_parcel)
    return new_parcel


def invalid_codes(codes):
    if not codes:
        return []
    head_clean = clean(codes[0])
    rest = invalid_codes(codes[1:])
    if not is_valid(head_clean):
        return [head_clean] + rest
    return rest