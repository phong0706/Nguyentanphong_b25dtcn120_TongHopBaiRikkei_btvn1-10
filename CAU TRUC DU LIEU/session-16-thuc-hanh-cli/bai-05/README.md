# Hệ thống xếp sản phẩm theo giá của Điện Máy Xanh

### 1. Bối cảnh & Vấn đề

![Nhân viên Điện Máy Xanh so ba cách xếp sản phẩm theo giá](minh_hoa.png)

*Nhân viên Điện Máy Xanh so ba cách xếp sản phẩm theo giá*

Trang ngành hàng gia dụng của **Điện Máy Xanh** có nút "Giá thấp đến cao". Đội kỹ thuật đang cân nhắc dùng thuật toán nào trong ba thuật toán đã học (Session 15), và muốn quyết định bằng **số đo**: số phép so sánh (không phụ thuộc máy) và thời gian chạy (phụ thuộc máy, đo bằng `timeit`).

Bạn xây dựng module **"Điện Máy Xanh Price Sort CLI"**: cùng một hàm `sort_products` chạy được cả ba thuật toán, trả kết quả và số phép so sánh, kèm chức năng đo thời gian.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_products()` có 5 sản phẩm `[mã, tên, giá]`. Thứ tự xếp: giá tăng dần, cùng giá thì mã nhỏ hơn trước. Mã dạng `DMX` và 3 chữ số (không phân biệt hoa thường); giá nguyên từ 10 đến 100.000 (nghìn đồng).

**Chức năng 1 — Xem sản phẩm theo giá**, menu phụ chọn `1. Selection sort`, `2. Bubble sort` (có cờ dừng sớm), `3. Insertion sort`; in danh sách rồi `Số phép so sánh: <k>` (đếm mỗi lần so hai sản phẩm, kể cả lần so làm vòng dừng).

**Chức năng 2 — Thêm sản phẩm.**

**Chức năng 3 — Đo thời gian** ba thuật toán với n = 500, 1.000, 2.000 sản phẩm ngẫu nhiên (`random.Random(5)`, dựng dữ liệu ngoài phần tính giờ).

**Chức năng 4 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `): `Mã phải có dạng DMX và 3 chữ số`, `Mã đã có: <mã>`, `Tên sản phẩm không được để trống`, `Giá phải là số nguyên từ 10 đến 100000`. Menu phụ sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.`

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== ĐIỆN MÁY XANH - XẾP SẢN PHẨM THEO GIÁ =====
1. Xem sản phẩm theo giá
2. Thêm sản phẩm
3. Đo thời gian ba thuật toán
4. Thoát
Chọn chức năng (1-4): 1
1. Selection sort
2. Bubble sort
3. Insertion sort
Chọn thuật toán (1-3): 3
DMX101 | Quạt đứng | 690 nghìn
DMX102 | Bàn ủi hơi nước | 690 nghìn
DMX107 | Máy xay sinh tố | 890 nghìn
DMX104 | Nồi cơm điện | 1290 nghìn
DMX110 | Lò vi sóng | 2190 nghìn
Số phép so sánh: 7

[menu chính]
Chọn chức năng (1-4): 1
1. Selection sort
2. Bubble sort
3. Insertion sort
Chọn thuật toán (1-3): 5
Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.

[menu chính]
Chọn chức năng (1-4): 2
Mã sản phẩm: dmx115
Tên sản phẩm: Ấm siêu tốc
Giá (nghìn đồng): 450
Đã thêm DMX115

[menu chính]
Chọn chức năng (1-4): 2
Mã sản phẩm: DMX101
Tên sản phẩm: Quạt trần
Giá (nghìn đồng): 900
Lỗi: Mã đã có: DMX101

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 3 in dạng sau (máy soạn đề, Python 3.13.18):

```plaintext
n | selection (ms) | bubble (ms) | insertion (ms)
500 | 13.1 | 13.7 | 5.8
1000 | 53.8 | 63.4 | 29.8
2000 | 206.1 | 253.7 | 111.2
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Cùng giá.** `DMX101` và `DMX102` cùng 690: `DMX101` trước, ở cả ba thuật toán.

**Bẫy 2 — Đếm đúng.** 100 sản phẩm đã xếp: 4950 / 99 / 99; xếp ngược: 4950 / 4950 / 4950.

**Bẫy 3 — Dữ liệu sai.** Mã sai dạng, mã trùng, giá ngoài khoảng, số thập phân, tên trống; lỗi không đổi danh sách.

**Bẫy 4 — Đo đúng phần cần đo.** Dữ liệu dựng trước khi bấm giờ; mỗi thuật toán xếp **bản chép** nên cùng đầu vào.

**Bẫy 5 — Không sửa danh sách gốc**; không dùng `sort()`, `sorted()`.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Chạy tay ba thuật toán trên 5 sản phẩm mẫu: số phép so sánh của từng thuật toán (phải ra 10 / 9 / 7).
- Bảng số đo chức năng 3 trên máy bạn, ghi phiên bản Python; khi n gấp đôi, thời gian mỗi thuật toán tăng bao nhiêu lần? Vì sao số phép so sánh là thước đo tốt hơn thời gian để so thuật toán?

**(2) Triển khai code**

- Viết các hàm trong `xep_san_pham.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 5 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session16_TH05`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-16-thuc-hanh-cli/bai-05 rồi chép các tệp vào kho: `xep_san_pham.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
