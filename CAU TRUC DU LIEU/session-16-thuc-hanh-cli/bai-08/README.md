# Hệ thống tìm tài xế gần nhất của Ahamove

### 1. Bối cảnh & Vấn đề

![Điều phối viên Ahamove tìm vài tài xế gần điểm lấy hàng nhất](minh_hoa.png)

*Điều phối viên Ahamove tìm vài tài xế gần điểm lấy hàng nhất*

Khi có đơn giao hàng mới, hệ thống **Ahamove** gửi đơn cho **k tài xế gần điểm lấy hàng nhất** (k từ 1 đến 10), ai nhận trước thì được giao. Trong một quận có hàng chục nghìn tài xế đang rảnh và mỗi phút có hàng trăm đơn, nên việc tìm k tài xế gần nhất phải rất nhanh.

Bản đầu tiên xếp cả danh sách tài xế theo khoảng cách rồi lấy k người đầu: đúng nhưng chậm khi danh sách dài. Đội kỹ thuật cần **hai giải pháp cùng kết quả** `nearest_v1`, `nearest_v2` để so sánh bằng số đo; giải pháp 2 không được xếp cả danh sách.

Bạn xây dựng module **"Ahamove Nearest Drivers CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_drivers()` có 6 tài xế `[mã, khoảng cách (m)]`; `check_k` có sẵn. Kết quả: gần trước; cùng khoảng cách thì mã nhỏ hơn trước. Mã dạng `AH` và 3 chữ số; khoảng cách nguyên từ 0 đến 20.000.

**Chức năng 1 — Tìm k tài xế gần nhất** (`Giải pháp 2: AH205 (120 m), AH202 (650 m)`).

**Chức năng 2 — Thêm tài xế đang rảnh.**

**Chức năng 3 — Chọn giải pháp** (menu phụ).

**Chức năng 4 — Đo** với n = 1.000, 2.000, 4.000 tài xế, k = 5.

**Chức năng 5 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `): `Mã tài xế phải có dạng AH và 3 chữ số`, `Tài xế đã có: <mã>`, `Khoảng cách phải là số nguyên từ 0 đến 20000`, `Số tài xế phải từ 1 đến <m>` (m = min(10, số tài xế)), `Giải pháp phải là 1 hoặc 2`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== AHAMOVE - TÀI XẾ GẦN NHẤT =====
1. Tìm k tài xế gần nhất
2. Thêm tài xế đang rảnh
3. Chọn giải pháp
4. Đo so sánh hai giải pháp
5. Thoát
Chọn chức năng (1-5): 1
Số tài xế cần tìm: 3
Giải pháp 2: AH205 (120 m), AH202 (650 m), AH204 (650 m)

[menu chính]
Chọn chức năng (1-5): 1
Số tài xế cần tìm: 7
Lỗi: Số tài xế phải từ 1 đến 6

[menu chính]
Chọn chức năng (1-5): 2
Mã tài xế: ah207
Khoảng cách (m): 0
Đã thêm AH207

[menu chính]
Chọn chức năng (1-5): 2
Mã tài xế: AH201
Khoảng cách (m): 500
Lỗi: Tài xế đã có: AH201

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 4 in dạng sau (máy soạn đề, Python 3.13.18):

```plaintext
n | giải pháp 1 (ms) | giải pháp 2 (ms)
1000 | 31.9 | 0.4
2000 | 122.3 | 0.9
4000 | 465.4 | 1.5
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Cùng khoảng cách.** `AH202` và `AH204` cùng 650 m: `AH202` trước, ở cả hai giải pháp.

**Bẫy 2 — k ngoài khoảng.** k = 0, k lớn hơn số tài xế hoặc hơn 10, chữ.

**Bẫy 3 — Không sửa danh sách tài xế** sau khi tìm (danh sách còn dùng cho đơn khác).

**Bẫy 4 — Dữ liệu lớn.** Giải pháp 2 với 50.000 tài xế, k = 5 trong 1 giây; không dùng `sort()`, `sorted()`.

**Bẫy 5 — Nhập sai.** Mã sai dạng hoặc trùng, khoảng cách sai, menu phụ và menu chính sai.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Đề xuất hai giải pháp (ý tưởng, hình danh sách làm việc sau mỗi bước với 6 tài xế mẫu và k = 3, mã giả); số phép so sánh của mỗi giải pháp theo n và k.
- Bảng so sánh 5 tiêu chí kèm số đo chức năng 4 trên máy bạn; chọn giải pháp; khi nào giải pháp kia lại hợp hơn (gợi ý: k gần n).

**(2) Triển khai code**

- Viết các hàm trong `tai_xe_gan.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 5 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session16_TH08`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-16-thuc-hanh-cli/bai-08 rồi chép các tệp vào kho: `tai_xe_gan.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
