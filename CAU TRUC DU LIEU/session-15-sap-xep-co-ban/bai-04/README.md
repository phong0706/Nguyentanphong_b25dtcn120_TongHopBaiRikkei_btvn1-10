# Lỗi báo cáo số phép so sánh của nhóm hạ tầng Lazada

### 1. Bối cảnh nghiệp vụ

![Báo cáo nói Selection sort rẻ nhất và list đã xếp không cần so lần nào; kỹ sư phải xem bộ đếm đang đếm nhầm thứ gì.](minh_hoa.png)

*Báo cáo nói Selection sort rẻ nhất và list đã xếp không cần so lần nào; kỹ sư phải xem bộ đếm đang đếm nhầm thứ gì.*

Bạn là kỹ sư phần mềm trong nhóm hạ tầng tìm kiếm của Lazada.

Mỗi giờ hệ thống xếp lại hàng nghìn list nhỏ: giá trên trang kết quả, thời gian giao, điểm uy tín shop. Dữ liệu mỗi lúc một khác: có list **đã xếp**, có list **gần xếp xong** vì vài món đổi giá, có list **xáo trộn**, có list **xếp ngược** từ hệ thống cũ. Nhóm cần một báo cáo để chọn thuật toán cho từng loại, nên đã viết ba hàm có bộ đếm (Lesson 04): `selection_sort_dem`, `bubble_sort_dem` (có cờ dừng sớm), `insertion_sort_dem`.

Đặc tả chung của ba hàm:

- Vẫn xếp list tại chỗ, tăng dần, như bản không đếm.
- Trả về số **phép so sánh hai phần tử dữ liệu** (`a[j] < a[min_index]`, `a[j] > a[j + 1]`, `a[j] > key`). Không đếm điều kiện vòng lặp `j >= 0` hay kiểm tra cờ.
- Mỗi lần so đếm đúng **một** lần, kể cả lần so mà không đổi chỗ và lần so làm vòng dịch của Insertion sort dừng lại. Quy tắc đặt bộ đếm: tăng 1 **ngay trên** dòng so sánh.

Theo Lesson 04, với n phần tử: Selection luôn n(n − 1)/2; Bubble và Insertion n − 1 khi đã xếp, n(n − 1)/2 khi xếp ngược.

Kịch bản kiểm tra (đoạn cuối tệp): bốn list 5 giá (nghìn đồng) thuộc bốn loại dữ liệu; in bảng số phép so sánh của ba hàm.

Kết quả đúng cần hiển thị:

```plaintext
Dữ liệu        Selection Bubble Insertion
đã xếp                10      4         4
gần xếp xong          10      7         5
xáo trộn              10      9         8
xếp ngược             10     10        10
```

### 2. Vấn đề hiện tại

Nhóm hạ tầng phản ánh khi đọc báo cáo:

- Báo cáo cho thấy Selection sort chỉ tốn 4 phép so sánh với mọi list 5 phần tử, ít hơn cả hai thuật toán kia; điều này trái với Lesson 04.
- Bubble sort và Insertion sort trên list đã xếp đều báo 0 phép so sánh, như thể máy không cần so gì mà vẫn biết list đã xếp.
- Với list xếp ngược, ba con số lại khớp với nhau, nên đợt kiểm thử trước chỉ thử list xếp ngược đã không thấy lỗi.

Nhắc lại kiến thức (Lesson 04):

- Đếm phép so sánh vì đó là việc lặp nhiều nhất và không phụ thuộc máy.
- Bộ đếm đặt ngay trước phép toán muốn đếm. Đặt trong khối `if` là đếm số lần đổi chỗ, không phải số phép so sánh.
- Danh sách đã xếp mà đếm ra 0 là dấu hiệu đếm sai chỗ.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `dem_so_sanh.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def selection_sort_dem(a):
    # Selection sort tại chỗ; trả về số phép so sánh hai phần tử.
    dem = 0
    n = len(a)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if a[j] < a[min_index]:
                min_index = j
        dem += 1
        a[i], a[min_index] = a[min_index], a[i]
    return dem


def bubble_sort_dem(a):
    # Bubble sort có cờ, tại chỗ; trả về số phép so sánh hai phần tử.
    dem = 0
    n = len(a)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if a[j] > a[j + 1]:
                dem += 1
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return dem


def insertion_sort_dem(a):
    # Insertion sort tại chỗ; trả về số phép so sánh hai phần tử.
    dem = 0
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            dem += 1
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return dem


if __name__ == "__main__":
    cases = [("đã xếp", [12, 18, 25, 31, 40]), ("gần xếp xong", [12, 25, 18, 31, 40]),
             ("xáo trộn", [31, 12, 40, 18, 25]), ("xếp ngược", [40, 31, 25, 18, 12])]
    print("Dữ liệu        Selection Bubble Insertion")
    for name, data in cases:
        print("%-14s %9d %6d %9d" % (name, selection_sort_dem(data[:]), bubble_sort_dem(data[:]),
                                       insertion_sort_dem(data[:])))
```

Kết quả hiển thị trên Console:

```plaintext
Dữ liệu        Selection Bubble Insertion
đã xếp                 4      0         0
gần xếp xong           4      1         1
xáo trộn               4      5         5
xếp ngược              4     10        10
```

Đối chiếu với kết quả đúng: cột Selection luôn 4 (đúng là 10); cột Bubble và Insertion bằng 0 khi đã xếp (đúng là 4) và thấp hơn thật ở các dòng khác. Chỉ dòng xếp ngược của Bubble và Insertion trùng số đúng.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Với mỗi hàm, chỉ ra dòng `dem += 1` đang đếm cái gì (số lượt, số lần đổi chỗ, số lần dịch...).
- Chạy tay `selection_sort_dem` trên list đã xếp: vòng trong chạy bao nhiêu lần ở mỗi lượt? Tổng số phép so sánh thật là bao nhiêu?
- Chạy tay `bubble_sort_dem` trên `[12, 25, 18, 31, 40]`: ghi từng cặp được so ở mỗi lượt và cặp nào đổi chỗ. Số phép so sánh thật và số mã hiện tại báo là bao nhiêu?
- Chạy tay `insertion_sort_dem` trên `[12, 25, 18, 31, 40]`: ở mỗi lượt, vòng dịch dừng vì lối ra nào? Lần so làm vòng dừng có được đếm không?
- Vì sao dòng xếp ngược của Bubble và Insertion trùng với số đúng dù bộ đếm đặt sai?
- Sau khi sửa, điền bảng bốn loại dữ liệu × ba thuật toán. Với từng loại dữ liệu, thuật toán nào nên dùng?
- Muốn đếm cả điều kiện `j >= 0`, số đếm đổi thế nào? Kết luận "gấp đôi n thì số đếm gấp bao nhiêu lần" có đổi không?
- Ghi bốn bộ dữ liệu thử: list rỗng; một phần tử; 100 phần tử đã xếp; 100 phần tử xếp ngược. Kèm số đếm mong đợi của từng hàm.

**(2) Sửa lỗi**

- Sửa bộ đếm trong cả ba hàm của `dem_so_sanh.py` đúng đặc tả. Không đổi tên hàm, tham số; hàm vẫn xếp đúng.
- Insertion sort được tách điều kiện vòng dịch để đếm cả lần so làm vòng dừng.
- Không sửa đoạn chạy thử.
- Chạy `python dem_so_sanh.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session15_Ex04`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-15-sap-xep-co-ban/bai-04 rồi chép các tệp vào kho: `dem_so_sanh.py`, `test_dem_so_sanh.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `dem_so_sanh.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
