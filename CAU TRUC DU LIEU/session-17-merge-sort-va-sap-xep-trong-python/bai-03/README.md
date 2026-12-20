# Lỗi báo cáo số phép so sánh của Merge sort ở nhóm hạ tầng FUTA

### 1. Bối cảnh nghiệp vụ

![Báo cáo số phép so sánh thấp bất thường và tỉ lệ khi n gấp đôi nhảy lung tung; kỹ sư phải xem bộ đếm.](minh_hoa.png)

*Báo cáo số phép so sánh thấp bất thường và tỉ lệ khi n gấp đôi nhảy lung tung; kỹ sư phải xem bộ đếm.*

Bạn là kỹ sư phần mềm trong nhóm hạ tầng của FUTA Bus Lines (xe Phương Trang).

Cuối năm, hệ thống phải xếp toàn bộ vé đã bán của từng tuyến để làm báo cáo. Trước khi chọn thuật toán, trưởng nhóm yêu cầu một **báo cáo số phép so sánh** của Merge sort trên dữ liệu thật, vì số đếm giống nhau trên mọi máy còn thời gian chạy thì không. Nhóm viết hai hàm có đếm (Lesson 03):

- `merge_dem(left, right)`: trộn hai list đã xếp, trả về `(list mới, số phép so sánh)`. Quy ước: **mỗi lần so `left[i]` với `right[j]` là một phép so sánh**, dù sau đó lấy bên nào; phần nối đuôi không so gì nên không tính.
- `merge_sort_dem(a)`: Merge sort có đếm; trường hợp cơ sở trả `(bản sao, 0)`; các trường hợp khác trả tổng của **ba** số: số của nửa trái, số của nửa phải và số của lần trộn cuối.

Theo phân tích ở Lesson 03, cây chia có khoảng log n tầng, mỗi tầng không quá n phép so sánh, nên khi n gấp đôi thì số đếm gấp **khoảng 2,2 lần** (không phải 2, cũng không phải 4).

Kịch bản kiểm tra (đoạn cuối tệp): đếm trên 5 chuyến giá 290, 250, 310, 250, 275; rồi đếm trên dữ liệu ngẫu nhiên `random.Random(17).sample(range(10 * n), n)` với n = 1.000, 2.000, 4.000 và in tỉ lệ so với lần trước.

Kết quả đúng cần hiển thị:

```plaintext
5 chuyến: ([250, 250, 275, 290, 310], 8)
n = 1000 | so sánh: 8711 | gấp: -
n = 2000 | so sánh: 19406 | gấp: 2.23
n = 4000 | so sánh: 42768 | gấp: 2.2
```

### 2. Vấn đề hiện tại

Trưởng nhóm hạ tầng phản ánh:

- Báo cáo cho 4.000 vé chỉ khoảng 4.000 phép so sánh, như thể Merge sort chạy trong O(n).
- Khi n gấp đôi, số đếm chỉ gấp 2,01 lần, không khớp mức khoảng 2,2 mà Lesson 03 đã phân tích.
- Kết quả xếp vẫn đúng thứ tự, nên đợt kiểm thử trước (chỉ so list kết quả) không phát hiện gì.

Nhắc lại kiến thức (Lesson 03):

- Bộ đếm tăng **ngay trước** mỗi phép so sánh hai phần tử dữ liệu, ở **mọi** vòng `while`.
- Số phép so sánh của Merge sort = tổng số của **mọi** lần trộn ở mọi tầng.
- Trộn `[10, 14, 29]` với `[13, 37]` tốn đúng 4 phép so sánh; Merge sort trên `[29, 10, 14, 37, 13]` tốn đúng 8.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `dem_so_sanh.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def merge_dem(left, right):
    # Trộn hai list đã xếp; trả về (list mới đã xếp, số phép so sánh hai phần tử dữ liệu).
    result = []
    i = 0
    j = 0
    dem = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            dem += 1
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result, dem


def merge_sort_dem(a):
    # Merge sort có đếm; trả về (list mới đã xếp, tổng số phép so sánh của mọi lần trộn).
    if len(a) <= 1:
        return a[:], 0
    mid = len(a) // 2
    left, dem_left = merge_sort_dem(a[:mid])
    right, dem_right = merge_sort_dem(a[mid:])
    merged, dem_merge = merge_dem(left, right)
    return merged, dem_left + dem_merge


if __name__ == "__main__":
    import random
    prices = [290, 250, 310, 250, 275]
    print("5 chuyến:", merge_sort_dem(prices))
    prev = 0
    for size in (1000, 2000, 4000):
        data = random.Random(17).sample(range(10 * size), size)
        dem = merge_sort_dem(data)[1]
        ratio = round(dem / prev, 2) if prev else "-"
        print("n =", size, "| so sánh:", dem, "| gấp:", ratio)
        prev = dem
```

Kết quả hiển thị trên Console:

```plaintext
5 chuyến: ([250, 250, 275, 290, 310], 2)
n = 1000 | so sánh: 988 | gấp: -
n = 2000 | so sánh: 1987 | gấp: 2.01
n = 4000 | so sánh: 3987 | gấp: 2.01
```

Đối chiếu với kết quả đúng: list xếp đúng, nhưng mọi số đếm đều thấp hơn thật nhiều lần (2 thay vì 8 với 5 chuyến) và tỉ lệ gấp 2,01 như một thuật toán O(n). Lỗi nằm ở chỗ đặt bộ đếm và chỗ cộng các số đếm.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay `merge_dem` hiện tại trên `[10, 14, 29]` và `[13, 37]`: mỗi vòng ghi cặp so sánh, nhánh chạy và `dem`. Hàm trả về mấy, thật ra có mấy phép so sánh?
- Dòng nào làm số đếm thiếu? Phép so sánh nào bị bỏ sót không đếm? Sửa thế nào để đếm cả hai nhánh mà chỉ cần một dòng?
- Vẽ cây chia của 5 chuyến trong kịch bản, ghi số phép so sánh của từng lần trộn; đánh dấu các lần trộn mà mã hiện tại không cộng vào tổng.
- Dòng nào làm `merge_sort_dem` bỏ sót? Khi bỏ số của mọi nửa phải, những lần trộn nào còn được cộng, và vì sao tổng chỉ còn cỡ n (tỉ lệ 2,01)?
- Sau khi sửa, số đếm cho 5 chuyến là bao nhiêu? Đối chiếu với cây chia ở câu 3.
- Với n = 4.000, trần "số tầng × n" là bao nhiêu (số tầng là số lần chia đôi 4.000 tới 1)? Số đếm thật nằm dưới trần bao nhiêu?
- Vì sao phần nối đuôi không được tính, và nếu tính thì trên 5 chuyến số đếm thành mấy?
- Ghi bốn bộ dữ liệu thử cho `merge_dem`: một bên rỗng; bên trái hết trước; bên phải hết trước; có phần tử bằng nhau. Kèm số đếm mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `merge_dem` và `merge_sort_dem` trong `dem_so_sanh.py` đúng quy ước. Không đổi tên hàm, tham số, kiểu trả về; không dùng `sort()`, `sorted()` trong hai hàm.
- Không sửa đoạn chạy thử.
- Chạy `python dem_so_sanh.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session17_Ex03`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-17-merge-sort-va-sap-xep-trong-python/bai-03 rồi chép các tệp vào kho: `dem_so_sanh.py`, `test_dem_so_sanh.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `dem_so_sanh.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
