# Lỗi ô "Chuyến rẻ nhất" trên ứng dụng FUTA

### 1. Bối cảnh nghiệp vụ

![Hai chuyến cùng giá 250 nghìn hiện chuyến 09:15 trước chuyến 05:30, còn nhập -1 thì vẫn ra năm chuyến.](minh_hoa.png)

*Hai chuyến cùng giá 250 nghìn hiện chuyến 09:15 trước chuyến 05:30, còn nhập -1 thì vẫn ra năm chuyến.*

Bạn là kỹ sư phần mềm trong nhóm ứng dụng đặt vé của FUTA Bus Lines (xe Phương Trang).

Ô **"Chuyến rẻ nhất"** trên màn hình tìm vé hiện mã của k chuyến giá thấp nhất; khách tự chọn k. Mỗi chuyến là tuple `(giờ khởi hành, giá, mã chuyến)`, list chuyến **luôn theo thứ tự giờ trong ngày**. Quy định hiển thị: **cùng giá thì chuyến sớm hơn đứng trước**.

Vì list đã theo thứ tự giờ, nhóm chỉ cần xếp theo giá bằng một cách xếp **ổn định**: các chuyến cùng giá giữ nguyên thứ tự giờ (Lesson 04). Nhóm tự viết `merge_sort_by(a, key)`: Merge sort theo hàm `key` (Lesson 02), dùng lại vòng trộn của Lesson 01, rồi `cheapest(trips, k)` lấy k chuyến đầu.

Đặc tả `cheapest(trips, k)`:

- Trả list mã k chuyến rẻ nhất, cùng giá thì chuyến sớm trước.
- k lớn hơn số chuyến thì trả mọi chuyến; **k <= 0 trả về `[]`** (khách xóa ô nhập hoặc nhập số âm).
- Không sửa `trips`.

Kịch bản kiểm tra (đoạn cuối tệp): sáu chuyến FT101 (05:30, 250), FT108 (06:30, 290), FT102 (07:00, 310), FT103 (09:15, 250), FT110 (10:00, 275), FT105 (13:00, 290); khách chọn k = 3, k = 2, nhập -1 và nhập 10.

Kết quả đúng cần hiển thị:

```plaintext
Ba chuyến rẻ nhất: ['FT101', 'FT103', 'FT110']
Hai chuyến rẻ nhất: ['FT101', 'FT103']
Khách nhập -1: []
Khách nhập 10: 6 chuyến
```

### 2. Vấn đề hiện tại

Khách hàng phản ánh:

- Chọn "2 chuyến rẻ nhất" thì thấy chuyến 09:15 trước chuyến 05:30, dù cùng giá 250 nghìn.
- Nhập -1 vào ô số chuyến, màn hình vẫn hiện năm chuyến thay vì báo trống.
- Với các tuyến mà mọi chuyến khác giá nhau, ô này luôn đúng.

Nhắc lại kiến thức (Lesson 01, 02, 04):

- Vòng trộn lấy bên trái khi **bằng nhau** (`<=`); đó là điều làm Merge sort **ổn định**.
- Phép xếp ổn định giữ thứ tự ban đầu của các phần tử có khóa bằng nhau.
- Lát cắt `a[:k]` với k âm **không** cho list rỗng: `a[:-1]` là mọi phần tử trừ phần tử cuối.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `chuyen_re_nhat.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def merge_sort_by(a, key):
    # Merge sort ổn định theo hàm key; trả list mới, không sửa a.
    if len(a) <= 1:
        return a[:]
    mid = len(a) // 2
    left = merge_sort_by(a[:mid], key)
    right = merge_sort_by(a[mid:], key)
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) < key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def cheapest(trips, k):
    # Mã của k chuyến rẻ nhất; cùng giá thì chuyến sớm trước; k <= 0 trả về [].
    ranked = merge_sort_by(trips, lambda t: t[1])
    return [t[2] for t in ranked[:k]]


if __name__ == "__main__":
    # (giờ khởi hành, giá nghìn đồng, mã chuyến), theo thứ tự giờ trong ngày
    trips = [("05:30", 250, "FT101"), ("06:30", 290, "FT108"), ("07:00", 310, "FT102"),
             ("09:15", 250, "FT103"), ("10:00", 275, "FT110"), ("13:00", 290, "FT105")]
    print("Ba chuyến rẻ nhất:", cheapest(trips, 3))
    print("Hai chuyến rẻ nhất:", cheapest(trips, 2))
    print("Khách nhập -1:", cheapest(trips, -1))
    print("Khách nhập 10:", len(cheapest(trips, 10)), "chuyến")
```

Kết quả hiển thị trên Console:

```plaintext
Ba chuyến rẻ nhất: ['FT103', 'FT101', 'FT110']
Hai chuyến rẻ nhất: ['FT103', 'FT101']
Khách nhập -1: ['FT103', 'FT101', 'FT110', 'FT105', 'FT108']
Khách nhập 10: 6 chuyến
```

Đối chiếu với kết quả đúng: FT103 (09:15) đứng trước FT101 (05:30) ở hai dòng đầu, và dòng thứ ba hiện năm mã thay vì `[]`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Vẽ cây chia của `merge_sort_by` trên sáu chuyến (theo giá), ghi từng lần trộn và kết quả của mã hiện tại.
- Ở lần trộn nào FT103 bị đưa lên trước FT101? Phép so sánh nào quyết định điều đó?
- Vì sao dấu `<` làm mất tính ổn định? Phát biểu tính ổn định và chỉ ra nó cần ở bước nào của vòng trộn.
- Vì sao lỗi không lộ ra khi mọi chuyến khác giá nhau?
- Với `k = -1`, `ranked[:k]` cho list nào? Với `k = 0` thì sao? Sửa ở đâu để mọi k <= 0 trả về `[]`?
- Nếu dùng `sorted(trips, key=lambda t: t[1])` thay cho `merge_sort_by`, kết quả có giữ quy định cùng giá thì chuyến sớm trước không? Vì sao?
- Độ phức tạp thời gian và bộ nhớ phụ của `cheapest` theo n chuyến. Khi k rất nhỏ (k = 3) và n lớn, có cách nào ít việc hơn không (chỉ nêu ý tưởng)?
- Ghi bốn bộ dữ liệu thử: k = 0; k lớn hơn số chuyến; list rỗng; ba chuyến cùng giá. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `merge_sort_by` và `cheapest` trong `chuyen_re_nhat.py` đúng đặc tả. Không đổi tên hàm, tham số; không dùng `sort()`, `sorted()`.
- Không sửa đoạn chạy thử.
- Chạy `python chuyen_re_nhat.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session17_Ex07`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-17-merge-sort-va-sap-xep-trong-python/bai-07 rồi chép các tệp vào kho: `chuyen_re_nhat.py`, `test_chuyen_re_nhat.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `chuyen_re_nhat.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
