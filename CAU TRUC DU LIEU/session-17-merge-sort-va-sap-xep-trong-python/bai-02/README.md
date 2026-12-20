# Lỗi nút "Giá thấp đến cao" làm mất chuyến trên ứng dụng FUTA

### 1. Bối cảnh nghiệp vụ

![Tuyến có 7 chuyến nhưng màn hình giá chỉ hiện 6, tuyến chưa mở bán thì ứng dụng đóng; kỹ sư phải xem hàm Merge sort.](minh_hoa.png)

*Tuyến có 7 chuyến nhưng màn hình giá chỉ hiện 6, tuyến chưa mở bán thì ứng dụng đóng; kỹ sư phải xem hàm Merge sort.*

Bạn là kỹ sư phần mềm trong nhóm ứng dụng đặt vé của FUTA Bus Lines (xe Phương Trang).

Mỗi tuyến có list giá vé (nghìn đồng) của các chuyến trong ngày, **theo thứ tự chuyến**, chưa xếp. Nút **"Giá thấp đến cao"** cần list giá tăng dần; báo cáo doanh thu vẫn cần list theo thứ tự chuyến, nên hàm xếp phải **trả list mới** và **không sửa** list vào. Nhóm dùng `merge_sort(a)` (Lesson 02) và hàm `merge` (Lesson 01) đã kiểm thử kỹ.

Đặc tả `merge_sort(a)`:

- Đầu vào: list giá `a`, có thể rỗng (tuyến chưa mở bán), có thể có giá trùng.
- Đầu ra: list mới gồm **đúng các phần tử** của `a`, tăng dần.
- Giải thuật: B1 list có không quá một phần tử thì trả về bản sao và dừng; B2 vị trí giữa `mid = len(a) // 2`; B3 nửa trái là các phần tử **trước** `mid`, nửa phải là các phần tử **từ** `mid` tới cuối; B4 sắp xếp từng nửa bằng chính giải thuật này; B5 trộn hai nửa đã xếp bằng `merge` và trả về kết quả.

Kịch bản kiểm tra (đoạn cuối tệp): tuyến TP.HCM – Nha Trang có 7 chuyến giá 290, 250, 310, 250, 275, 330, 265; in list gốc, list xếp, giá thấp nhất và số chuyến; rồi in kết quả của một tuyến chưa mở bán (list rỗng).

Kết quả đúng cần hiển thị:

```plaintext
Giá theo thứ tự chuyến: [290, 250, 310, 250, 275, 330, 265]
Giá thấp đến cao: [250, 250, 265, 275, 290, 310, 330]
Giá thấp nhất: 250 | Số chuyến: 7
Tuyến chưa mở bán: []
```

### 2. Vấn đề hiện tại

Khách hàng và nhóm vận hành phản ánh:

- Bấm "Giá thấp đến cao" trên tuyến Nha Trang chỉ thấy 4 chuyến, trong khi lịch có 7 chuyến; cả hai chuyến 250 nghìn, rẻ nhất tuyến, đều biến mất.
- Mở một tuyến chưa mở bán thì ứng dụng báo lỗi và đóng màn hình.
- Các tuyến chỉ có một chuyến thì vẫn hiện đúng.

Nhắc lại kiến thức (Lesson 02):

- Trường hợp cơ sở phải gồm **cả list rỗng** và list một phần tử.
- Hai nửa `a[:mid]` và `a[mid:]` cộng lại phải đủ mọi phần tử của `a`.
- Kiểm tra hàm đệ quy bằng ba câu hỏi: cơ sở đúng? ghép đúng? mỗi lời gọi tiến về cơ sở? Luôn thử cả đầu vào rỗng.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `gia_ve.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def merge(left, right):
    # Trộn hai list đã xếp tăng dần thành list mới đã xếp (Lesson 01, đã kiểm thử).
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(a):
    # Trả về list mới gồm các giá của a xếp tăng dần; không sửa a.
    if len(a) == 1:
        return a[:]
    mid = len(a) // 2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid + 1:])
    return merge(left, right)


if __name__ == "__main__":
    prices = [290, 250, 310, 250, 275, 330, 265]
    ranking = merge_sort(prices)
    print("Giá theo thứ tự chuyến:", prices)
    print("Giá thấp đến cao:", ranking)
    print("Giá thấp nhất:", ranking[0], "| Số chuyến:", len(ranking))
    print("Tuyến chưa mở bán:", merge_sort([]))
```

Kết quả hiển thị trên Console:

```plaintext
Giá theo thứ tự chuyến: [290, 250, 310, 250, 275, 330, 265]
Giá thấp đến cao: [265, 275, 290, 310]
Giá thấp nhất: 265 | Số chuyến: 4
Traceback (most recent call last):
  ...
  [Previous line repeated 996 more times]
RecursionError: maximum recursion depth exceeded
```

Đối chiếu với kết quả đúng: list xếp chỉ còn 4 trong 7 chuyến, mất 250, 250 và 330, và lời gọi với tuyến chưa mở bán làm chương trình dừng với `RecursionError`. Hàm `merge` đã kiểm thử kỹ, nên lỗi nằm trong `merge_sort`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Vẽ cây chia của mã hiện tại cho list giá của kịch bản: mỗi nút ghi list được gọi, `mid` và hai nửa. Phần tử nào bị mất ở mỗi lần chia?
- Dòng nào làm mất phần tử? Lỗi này trái với bước nào (B1 đến B5)? Vì sao list một phần tử không bị ảnh hưởng?
- Với `merge_sort([])`, ghi ba lần gọi đầu tiên: `len(a)`, `mid`, hai nửa. Câu hỏi nào trong ba câu hỏi kiểm tra đệ quy trả lời "không"?
- Còn đầu vào nào khác (ngoài list rỗng) làm mã hiện tại gọi đệ quy mãi? Gợi ý: với nửa phải `a[mid + 1:]`, list hai phần tử chia ra sao?
- Sau khi sửa, vẽ lại cây chia và ghi các lần trộn kèm số phép so sánh của từng lần; tổng là bao nhiêu?
- Vì sao trường hợp cơ sở trả `a[:]` chứ không trả `a`? Viết một đoạn ngắn cho thấy khác biệt với list một phần tử.
- Độ sâu đệ quy nhiều nhất của hàm đúng khi n = 7 và khi n = 4.000 là bao nhiêu?
- Ghi bốn bộ dữ liệu thử: list rỗng; một phần tử; hai phần tử giảm dần; có giá trùng. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `merge_sort` trong `gia_ve.py` đúng đặc tả. Không đổi tên hàm, tham số; không sửa `merge`; không dùng `sort()`, `sorted()`.
- Không sửa đoạn chạy thử.
- Chạy `python gia_ve.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session17_Ex02`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-17-merge-sort-va-sap-xep-trong-python/bai-02 rồi chép các tệp vào kho: `gia_ve.py`, `test_gia_ve.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `gia_ve.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
