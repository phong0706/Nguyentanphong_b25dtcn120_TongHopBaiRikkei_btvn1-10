from bisect import bisect_left, bisect_right

LIMITS = [500, 1000, 2000, 5000]          # gam, mỗi mức tính "đến" ngưỡng (gồm cả ngưỡng)
FEES = [22000, 27000, 33000, 45000, 60000]  # đồng; mức cuối cho kiện trên 5.000 g


def shipping_fee(weight):
    # Cước giao nội thành theo khối lượng (gam).
    return FEES[bisect_right(LIMITS, weight)]


if __name__ == "__main__":
    for weight in [350, 500, 501, 1000, 2000, 5000, 7200, 0, -50]:
        print(weight, "g ->", shipping_fee(weight))
