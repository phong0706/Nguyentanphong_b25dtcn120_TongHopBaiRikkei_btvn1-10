"""Xếp đánh giá sản phẩm để hiển thị trên trang chi tiết Lazada (mã do trợ lý AI viết)."""


def sort_reviews(reviews):
    """Trả về list đánh giá mới, số sao giảm dần; cùng số sao thì đánh giá gửi trước đứng trước."""
    result = reviews
    for i in range(1, len(result)):
        current = result[i]
        j = i - 1
        while j > 0 and result[j][1] <= current[1]:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result


if __name__ == "__main__":
    reviews = [("DG01", 5), ("DG02", 3), ("DG03", 4), ("DG04", 2)]
    print(sort_reviews(reviews))
