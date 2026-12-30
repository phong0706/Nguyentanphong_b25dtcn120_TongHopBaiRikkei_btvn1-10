def build_prefix(nightly):
    # Mảng cộng dồn: prefix[k] = tổng giá k đêm đầu.
    prefix = []
    total = 0
    for price in nightly:
        total += price
        prefix.append(total)
    return prefix


def stay_total(prefix, checkin, checkout):
    # Tổng giá các đêm từ checkin đến trước checkout (đêm trả phòng không tính).
    return prefix[checkout] - prefix[checkin]


def report(nightly, checkin, checkout):
    # Dòng báo giá cho khách: số đêm và tổng tiền.
    prefix = build_prefix(nightly)
    nights = checkout - checkin + 1
    return f"Nhận {checkin}, trả {checkout}: {nights} đêm, {stay_total(prefix, checkin, checkout)} nghìn đồng"


if __name__ == "__main__":
    nightly = [800, 800, 950, 1200, 1200, 800, 750]
    for checkin, checkout in [(2, 5), (5, 6), (0, 1), (0, 7)]:
        print(report(nightly, checkin, checkout))
