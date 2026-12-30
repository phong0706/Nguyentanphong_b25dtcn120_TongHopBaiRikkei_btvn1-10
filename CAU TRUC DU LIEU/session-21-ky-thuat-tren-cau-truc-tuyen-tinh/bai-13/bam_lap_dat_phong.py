"""Phát hiện lượt bấm "Đặt phòng" bị lặp trong k bản ghi gần nhất trên iVIVU: bảng băm nhớ vị trí gần nhất."""


def key_of(record):
    """Có sẵn. Khóa so sánh của một bản ghi (mã khách, mã phòng, ngày): bỏ khoảng trắng, đổi chữ hoa."""
    return tuple(part.strip().upper() for part in record)


def first_repeat_brute(records, k):
    """Vét cạn để đối chiếu: trả (i, j) với j nhỏ nhất sao cho có i < j, j - i <= k, cùng khóa (i lớn nhất có thể); không có thì None."""
    raise NotImplementedError


def repeats_within(records, k):
    """Duyệt một lượt: list vị trí j (tăng dần) mà bản ghi cùng khóa gần nhất đứng trước nó cách không quá k vị trí."""
    raise NotImplementedError


def first_repeat(records, k):
    """Như first_repeat_brute nhưng chỉ duyệt một lượt với từ điển: trả (vị trí gần nhất cùng khóa, j) của lượt lặp đầu tiên, hoặc None."""
    raise NotImplementedError


def clean(records, k):
    """List mới gồm các bản ghi không bị coi là bấm lặp, giữ nguyên thứ tự; không đổi list records."""
    raise NotImplementedError


def repeat_line(records, k):
    """Dòng tổng kết: "k = 2: 2 lượt bấm lặp ở dòng 3, 9; giữ 7/9 bản ghi" hoặc "k = 0: không có lượt bấm lặp; giữ 9/9 bản ghi"."""
    raise NotImplementedError


if __name__ == "__main__":
    records = [("KH07", "P204", "12/03"), ("KH11", "P101", "12/03"), ("KH07", "P204", "12/03"), ("KH20", "P305", "13/03"),
               (" kh11", "p101 ", "12/03"), ("KH07", "P204", "14/03"), ("KH20", "P305", "13/03"), ("KH07", "P204", "12/03"),
               ("KH07", "P204", "12/03")]
    for k in [2, 3, 5, 1, 0]:
        print(repeat_line(records, k))
    print(first_repeat(records, 2), first_repeat(records, 1), first_repeat(records, 0))
    print(len(clean(records, 3)), clean(records, 3)[-1])
