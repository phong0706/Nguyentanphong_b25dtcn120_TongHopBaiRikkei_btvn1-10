# Hệ thống lọc sản phẩm theo giá của Điện máy Nguyễn Kim

### 1. Bối cảnh & Vấn đề

![Khách hàng lọc sản phẩm Nguyễn Kim theo giá](minh_hoa.png)

*Khách hàng lọc sản phẩm Nguyễn Kim theo giá*

Trang bán hàng của **Điện máy Nguyễn Kim** cho khách lọc sản phẩm theo giá và gợi ý sản phẩm **vừa túi tiền nhất**. Danh mục luôn **xếp theo giá rồi theo mã**.

Bản cũ duyệt cả danh mục mỗi lần lọc và so `<` ở hai đầu, nên sản phẩm có giá **đúng bằng** mức khách nhập bị loại. Yêu cầu: mọi truy vấn chỉ dùng **`bisect` và lát cắt** (Session 19), không vòng lặp, tính cả hai đầu khoảng; thêm sản phẩm vào đúng chỗ.

Bạn xây dựng **"Nguyễn Kim Price Filter CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_catalog()` gồm 8 bộ `(giá, mã, tên)` đã xếp. Giá nhập là số nguyên từ 0 đến 200.000.000, được viết dấu chấm (`check_price` có sẵn). Mỗi danh sách kết thúc bằng `Có <n> sản phẩm`.

- **Chức năng 1 — Xem danh mục.**

- **Chức năng 2 — Lọc theo giá**, menu phụ: `1` trong khoảng [từ, đến], `2` dưới mức giá (nhỏ hơn hẳn), `3` từ mức giá trở lên, `4` quay lại.

- **Chức năng 3 — Gợi ý theo ngân sách**: `Vừa túi tiền nhất: …` (đắt nhất không quá ngân sách) và `Rẻ nhất vượt ngân sách: …`; không có thì in `không có`.

- **Chức năng 4 — Thêm sản phẩm** (giá, mã `NK` và 4 chữ số, tên 1 đến 40 ký tự): in `Đã thêm <mã> ở vị trí <i>` (từ 1).

- **Chức năng 5 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `): `Giá phải là số nguyên từ 0 đến 200000000`, `Khoảng giá không hợp lệ: <từ> - <đến>`, `Lựa chọn lọc phải từ 1 đến 4`, `Mã sản phẩm phải có dạng NK và 4 chữ số`, `Mã sản phẩm đã có: <mã>`, `Tên sản phẩm phải có từ 1 đến 40 ký tự`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== NGUYỄN KIM - LỌC SẢN PHẨM THEO GIÁ =====
1. Xem danh mục
2. Lọc theo giá
3. Gợi ý theo ngân sách
4. Thêm sản phẩm
5. Thoát
Chọn chức năng (1-5): 1
1. NK1007 | Nồi chiên không dầu | 2.490.000đ
2. NK1002 | Máy lọc không khí | 3.990.000đ
3. NK1005 | Lò vi sóng | 3.990.000đ
4. NK1001 | Máy giặt 8kg | 6.490.000đ
5. NK1004 | Tủ lạnh 300L | 8.990.000đ
6. NK1008 | Điều hòa 1HP | 8.990.000đ
7. NK1003 | Tivi 55 inch | 12.990.000đ
8. NK1006 | Laptop văn phòng | 24.990.000đ
Có 8 sản phẩm

[menu chính]
Chọn chức năng (1-5): 2
1. Trong khoảng giá
2. Dưới mức giá
3. Từ mức giá trở lên
4. Quay lại
Chọn cách lọc (1-4): 1
Giá từ: 3.990.000
Giá đến: 8990000
1. NK1002 | Máy lọc không khí | 3.990.000đ
2. NK1005 | Lò vi sóng | 3.990.000đ
3. NK1001 | Máy giặt 8kg | 6.490.000đ
4. NK1004 | Tủ lạnh 300L | 8.990.000đ
5. NK1008 | Điều hòa 1HP | 8.990.000đ
Có 5 sản phẩm

[menu chính]
Chọn chức năng (1-5): 2
1. Trong khoảng giá
2. Dưới mức giá
3. Từ mức giá trở lên
4. Quay lại
Chọn cách lọc (1-4): 1
Giá từ: 9000000
Giá đến: 3000000
Lỗi: Khoảng giá không hợp lệ: 9.000.000đ - 3.000.000đ

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Đúng bằng hai đầu.** Khoảng 3.990.000 đến 8.990.000 có đủ 5 sản phẩm, gồm cả các sản phẩm đúng bằng hai mức.

**Bẫy 2 — Khoảng ngược, khoảng rỗng.** Giá từ lớn hơn giá đến thì báo lỗi; khoảng không có sản phẩm in `Có 0 sản phẩm`.

**Bẫy 3 — Ngân sách ở hai đầu.** Nhỏ hơn hoặc lớn hơn mọi giá: một dòng gợi ý là `không có`; danh mục rỗng: cả hai.

**Bẫy 4 — Thêm vào nhóm cùng giá.** `NK1009` giá 3.990.000 đứng sau `NK1002`, `NK1005`; dữ liệu sai thì không thêm.

**Bẫy 5 — Danh mục lớn.** 100.000 sản phẩm, truy vấn trong 2 giây; hàm lọc và gợi ý không dùng `for`, `while`.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Mốc tìm cho `bisect_left` của mỗi truy vấn; vì sao bộ `(giá,)` đứng trước mọi sản phẩm cùng giá; bảng vị trí của các mốc 3.990.000, 4.000.000, 8.990.000, 9.000.000.
- Vì sao "giá đến" dùng mốc `giá đến + 1`; `bisect_right(catalog, (giá đến,))` sai ở đâu.
- Big-O của truy vấn và của thêm sản phẩm.

**(2) Triển khai code**

- Viết các hàm trong `loc_gia.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session20_TH03`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-20-thuc-hanh-cli/bai-03 rồi chép các tệp vào kho: `loc_gia.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
