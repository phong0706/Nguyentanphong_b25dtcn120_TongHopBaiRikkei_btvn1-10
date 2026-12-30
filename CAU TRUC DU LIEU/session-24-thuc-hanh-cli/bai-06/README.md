# Công cụ đếm bước tìm giá vé của Traveloka

### 1. Bối cảnh & Vấn đề

![Hai cách tìm giá vé của Traveloka cho cùng kết quả nhưng số bước khác hẳn nhau](minh_hoa.png)

*Hai cách tìm giá vé của Traveloka cho cùng kết quả nhưng số bước khác hẳn nhau*

Trang tìm chuyến bay của **Traveloka** giữ danh sách giá vé **đã xếp tăng dần** và cần tìm **vị trí đầu tiên** của một mức giá. Hai kỹ sư tranh luận: tìm tuần tự "đủ nhanh" hay phải đổi sang tìm nhị phân. Đo bằng đồng hồ trên máy mỗi người cho số khác nhau, không ai thuyết phục được ai.

Anh Hùng đề nghị một thước đo không phụ thuộc máy: **đếm số bước**. Cho mỗi cách tìm tự đếm số lần nó phải xem một phần tử, chạy trên **trường hợp xấu nhất** ở các kích thước gấp đôi dần, rồi nhìn số bước tăng thế nào.

Bạn xây dựng **"Traveloka Step Counter CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_prices()` gồm 10 giá vé (nghìn đồng), có giá trùng. Hai hàm tìm trả `(vị trí từ 0 hoặc -1, số bước)`:

- `linear_steps`: xem từng phần tử từ trái sang, mỗi phần tử đem so là một bước, gặp giá cần tìm thì dừng.
- `binary_steps`: `lo = 0`, `hi = số phần tử`; lặp khi `lo < hi` với `mid = (lo + hi) // 2`; `prices[mid] < target` thì `lo = mid + 1`, ngược lại `hi = mid`. Mỗi vòng lặp là một bước.

`worst_case(n)` trả `n` giá 100, 110, 120, … và giá cần tìm lớn hơn giá cuối 5 đơn vị.

- **Chức năng 1 — Xem danh sách giá**, cuối cùng `Có <n> chuyến`.

- **Chức năng 2 — Tìm một giá vé** (1 đến 99999): in `Giá <g>: tuần tự <kết quả> sau <a> bước | nhị phân <kết quả> sau <b> bước`, kết quả là `vị trí <i>` (từ 1) hoặc `không có`.

- **Chức năng 3 — Bảng số bước ở trường hợp xấu nhất**: nhập từ 2 đến 6 kích thước gấp đôi dần. Mỗi kích thước in `n = <n> | tuần tự <a> bước | nhị phân <b> bước`, rồi dòng `Gấp đôi n: tuần tự tăng <r> lần, nhị phân thêm <d> bước` tính từ hai dòng cuối.

- **Chức năng 4 — Thoát**: in `Tạm biệt!`.

Thông báo lỗi (in sau `Lỗi: `): `Giá vé phải là số nguyên từ 1 đến 99999`, `Cần từ 2 đến 6 kích thước`, `Kích thước đầu phải là số nguyên từ 1 đến 1000000`, `Mỗi kích thước phải gấp đôi kích thước trước: cần <n>`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== TRAVELOKA - ĐẾM BƯỚC TÌM GIÁ VÉ =====
1. Xem danh sách giá
2. Tìm một giá vé
3. Bảng số bước ở trường hợp xấu nhất
4. Thoát
Chọn chức năng (1-4): 1
Giá vé (nghìn đồng): 890 950 950 1120 1250 1250 1250 1490 1680 2150
Có 10 chuyến

[menu chính]
Chọn chức năng (1-4): 2
Giá vé cần tìm: 1250
Giá 1250: tuần tự vị trí 5 sau 5 bước | nhị phân vị trí 5 sau 4 bước

[menu chính]
Chọn chức năng (1-4): 2
Giá vé cần tìm: 2150
Giá 2150: tuần tự vị trí 10 sau 10 bước | nhị phân vị trí 10 sau 3 bước

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Giá trùng.** Giá 1250 có ba chuyến: cả hai cách phải trả vị trí 5, không phải vị trí 6 hay 7.

**Bẫy 2 — Không có giá.** Giá 1000 nằm giữa hai giá: tuần tự đi hết 10 bước; nhị phân trả `không có`, không trả vị trí chèn.

**Bẫy 3 — Danh sách rỗng, một phần tử.** Rỗng: `(-1, 0)` ở cả hai cách.

**Bẫy 4 — Tự viết vòng lặp.** Không dùng `in`, `index`, `count`, module `bisect`: các hàm đó không đếm được bước.

**Bẫy 5 — Kích thước lớn.** Bảng đến 1.000.000 phần tử trong 3 giây; 20.000 lượt tìm nhị phân trong 2 giây.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Bảng chạy tay `binary_steps` với giá 1250 và giá 1000 trên dữ liệu mẫu: `lo`, `hi`, `mid`, `prices[mid]`, nhánh đã chạy ở từng bước.
- Vì sao điều kiện `prices[mid] < target` cho vị trí đầu tiên khi có giá trùng; nếu đổi thành `<=` thì kết quả là gì.
- Từ bảng số bước của bạn ở 4 kích thước: độ phức tạp của mỗi cách và lý do; vì sao đếm bước cho kết luận giống nhau trên mọi máy còn đo thời gian thì không.

**(2) Triển khai code**

- Viết các hàm trong `dem_buoc.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session24_TH06`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-24-thuc-hanh-cli/bai-06 rồi chép các tệp vào kho: `dem_buoc.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
