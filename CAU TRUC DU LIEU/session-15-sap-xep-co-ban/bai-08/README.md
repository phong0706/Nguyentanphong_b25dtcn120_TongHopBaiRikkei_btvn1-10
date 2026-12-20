# Lỗi bộ chọn thuật toán sắp xếp theo loại dữ liệu của Lazada

### 1. Bối cảnh nghiệp vụ

![Hệ thống phải nhìn list giá rồi chọn cách xếp; bộ chọn đang làm sập trang và gợi ý sai.](minh_hoa.png)

*Hệ thống phải nhìn list giá rồi chọn cách xếp; bộ chọn đang làm sập trang và gợi ý sai.*

Bạn là kỹ sư phần mềm trong nhóm hạ tầng tìm kiếm của Lazada.

Lesson 04 cho thấy loại dữ liệu quyết định thuật toán nên dùng: list **đã xếp** thì không cần làm gì; **gần xếp xong** thì Insertion sort chỉ tốn cỡ n phép so sánh; **xếp ngược** thì chỉ cần đảo list; **xáo trộn** thì dùng `sorted()` của Python. Trước mỗi lần xếp list giá của một trang, hệ thống gọi hai hàm để chọn cách xếp:

- `count_out_of_order(prices)`: đếm số **cặp kề nhau sai thứ tự**, tức các vị trí `k` mà `prices[k] > prices[k + 1]`. Giá **bằng nhau** là đúng thứ tự, không tính. List n phần tử có n − 1 cặp kề nhau.
- `choose_algorithm(prices)`: trả về một trong bốn chuỗi, xét **theo đúng thứ tự** sau:
  - 0 cặp lệch: `Đã xếp: không cần xếp` (list rỗng và list một phần tử cũng thuộc loại này);
  - mọi cặp đều lệch (n − 1 cặp): `Xếp ngược: đảo list`;
  - 1 hoặc 2 cặp lệch: `Gần xếp xong: Insertion sort`;
  - còn lại: `Xáo trộn: sorted()`.

Kịch bản kiểm tra (đoạn cuối tệp): sáu list giá: đã xếp có giá trùng; gần xếp xong; xếp ngược; xáo trộn; một phần tử; rỗng. In số cặp lệch và gợi ý của từng list.

Kết quả đúng cần hiển thị:

```plaintext
[75, 99, 99, 129, 149] -> 0 | Đã xếp: không cần xếp
[75, 129, 99, 149, 199] -> 1 | Gần xếp xong: Insertion sort
[459, 389, 259, 149, 99] -> 4 | Xếp ngược: đảo list
[259, 99, 389, 149, 459, 129] -> 3 | Xáo trộn: sorted()
[120] -> 0 | Đã xếp: không cần xếp
[] -> 0 | Đã xếp: không cần xếp
```

### 2. Vấn đề hiện tại

Nhóm hạ tầng phản ánh:

- Trang tìm kiếm báo lỗi và tắt ngay ở list đầu tiên, nên chưa ai thấy gợi ý nào.
- Bản thử nghiệm trước (đã "vá" lỗi tắt trang bằng cách bỏ qua list có lỗi) cho thấy list đã xếp nhưng có hai món cùng giá bị coi là "gần xếp xong" và bị xếp lại vô ích.
- Shop chỉ có một món bị gợi ý "đảo list".

Nhắc lại kiến thức (Lesson 02, 04):

- List n phần tử có n − 1 cặp kề nhau; vòng duyệt cặp `(k, k + 1)` chỉ chạy tới `n − 2`.
- "Sai thứ tự" là phần tử trước **lớn hơn** phần tử sau. Hai giá bằng nhau không cần đổi chỗ, giống điều kiện `>` của Bubble sort.
- Khi các nhánh `if` có thể cùng đúng, thứ tự xét quyết định kết quả. Luôn thử list rỗng và list một phần tử.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `chon_cach_xep.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def count_out_of_order(prices):
    # Số cặp kề nhau sai thứ tự (phần tử trước LỚN HƠN phần tử sau); giá bằng nhau không tính.
    count = 0
    for k in range(len(prices)):
        if prices[k] >= prices[k + 1]:
            count += 1
    return count


def choose_algorithm(prices):
    # Gợi ý cách xếp theo mức độ lệch của list (Lesson 04).
    bad = count_out_of_order(prices)
    if bad == len(prices) - 1:
        return "Xếp ngược: đảo list"
    if bad == 0:
        return "Đã xếp: không cần xếp"
    if bad <= 2:
        return "Gần xếp xong: Insertion sort"
    return "Xáo trộn: sorted()"


if __name__ == "__main__":
    lists = [[75, 99, 99, 129, 149], [75, 129, 99, 149, 199], [459, 389, 259, 149, 99],
             [259, 99, 389, 149, 459, 129], [120], []]
    for prices in lists:
        print(prices, "->", count_out_of_order(prices), "|", choose_algorithm(prices))
```

Kết quả hiển thị trên Console:

```plaintext
Traceback (most recent call last):
  ...
    if prices[k] >= prices[k + 1]:
IndexError: list index out of range
```

Chương trình dừng ngay ở list đầu tiên với `IndexError`, chưa in được dòng nào. Sửa riêng lỗi này vẫn chưa đủ: đề còn các lỗi về giá bằng nhau và về list một phần tử (xem câu hỏi ở mục 4).

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay `count_out_of_order` của mã hiện tại trên `[75, 99, 99, 129, 149]`: ghi `k`, cặp được so và kết quả. Lỗi xảy ra ở `k` bằng bao nhiêu?
- Giả sử chỉ sửa phạm vi vòng lặp: list `[75, 99, 99, 129, 149]` đếm được mấy cặp lệch, và nhận gợi ý gì? Dòng nào gây ra?
- Với list `[120]`: `bad` bằng bao nhiêu, `len(prices) - 1` bằng bao nhiêu? Vì sao `choose_algorithm` trả "đảo list"? Sửa bằng cách nào mà không thêm trường hợp riêng cho list một phần tử?
- Có bao nhiêu lỗi tất cả? Với mỗi lỗi, nêu dữ liệu nhỏ nhất làm lộ lỗi.
- List xếp ngược có n phần tử thì có bao nhiêu cặp lệch? Vì sao chỉ cần đảo list thay vì chạy Bubble sort (tính số phép so sánh của Bubble sort cho n = 1.000)?
- Chi phí của `count_out_of_order` là bao nhiêu phép so sánh? So với số phép so sánh Insertion sort tốn trên list gần xếp xong, việc "đo trước" có đáng không?
- Tìm một list có đúng 1 cặp lệch nhưng Insertion sort vẫn tốn nhiều phép so sánh (gợi ý: phần tử nhỏ nhất đứng cuối). Ghi số phép so sánh với n = 6.
- Ghi sáu bộ dữ liệu thử: rỗng; một phần tử; hai phần tử bằng nhau; hai phần tử giảm dần; có giá trùng đã xếp; xáo trộn. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `count_out_of_order` và `choose_algorithm` trong `chon_cach_xep.py` đúng đặc tả. Không đổi tên hàm, tham số, chuỗi gợi ý.
- Không sửa đoạn chạy thử.
- Chạy `python chon_cach_xep.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session15_Ex08`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-15-sap-xep-co-ban/bai-08 rồi chép các tệp vào kho: `chon_cach_xep.py`, `test_chon_cach_xep.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `chon_cach_xep.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
