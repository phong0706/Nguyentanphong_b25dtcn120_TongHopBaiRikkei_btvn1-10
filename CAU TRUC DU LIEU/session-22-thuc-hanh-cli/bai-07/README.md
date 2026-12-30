# Hệ thống đếm cách dùng hết mã giảm giá của sàn Sendo

### 1. Bối cảnh & Vấn đề

![Nhóm khuyến mãi Sendo kiểm tra một mã giảm giá có bao nhiêu cách dùng hết](minh_hoa.png)

*Nhóm khuyến mãi Sendo kiểm tra một mã giảm giá có bao nhiêu cách dùng hết*

Mã giảm giá của sàn **Sendo** chỉ dùng được khi giỏ hàng có **đúng hai sản phẩm của cùng một gian hàng** và tổng giá **bằng đúng** giá trị mã. Trước khi phát mã, nhóm khuyến mãi cần biết với mỗi gian hàng có **bao nhiêu cách ghép** như vậy. Hai sản phẩm khác nhau có cùng giá là hai lựa chọn khác nhau.

Bản đầu tiên thử mọi cặp sản phẩm. Kết quả đúng, nhưng gian hàng lớn có 200.000 sản phẩm thì mỗi lượt đếm mất hàng giờ. Đội kỹ thuật cần **hai giải pháp cùng kết quả** `count_pairs_v1` (thử mọi cặp) và `count_pairs_v2` (bảng băm, Session 21), đổi được giữa chừng, và **đo** để quyết định.

Bạn xây dựng **"Sendo Voucher Counter CLI"**.

### 2. Yêu cầu nghiệp vụ

`make_prices()` cho list giá (nghìn đồng) theo thứ tự đăng bán, có nhiều giá trùng. Một **cách ghép** là một cặp vị trí `i < j`. Hai hàm đếm không sửa list.

- **Chức năng 1 — Xem giá sản phẩm.**

- **Chức năng 2 — Chọn giải pháp** (menu phụ; chương trình bắt đầu với giải pháp 2): in `Đang dùng giải pháp <1 hoặc 2>`.

- **Chức năng 3 — Đếm cho một mã giảm giá**: in `Mã <giá trị>: <c> cách ghép`.

- **Chức năng 4 — Đếm cho nhiều mã**: nhập `200; 240`, in một dòng cho mỗi mã, dùng giải pháp đang chọn.

- **Chức năng 5 — Đo** n = 500, 1.000, 2.000 sản phẩm (`benchmark` có sẵn).

- **Chức năng 6 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `): `Giải pháp phải là 1 hoặc 2`, `Mã giảm giá phải là số nguyên từ 1 đến 100000`, `Mã thứ <k>: <lỗi>`, `Chưa nhập mã giảm giá nào`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== SENDO - ĐẾM CÁCH DÙNG HẾT MÃ GIẢM GIÁ =====
1. Xem giá sản phẩm
2. Chọn giải pháp
3. Đếm cho một mã giảm giá
4. Đếm cho nhiều mã
5. Đo so sánh hai giải pháp
6. Thoát
Chọn chức năng (1-6): 1
Giá (nghìn đồng): 120, 80, 200, 120, 150, 50, 80, 120, 170, 100
Có 10 sản phẩm

[menu chính]
Chọn chức năng (1-6): 3
Mã giảm giá (nghìn đồng): 200
Mã 200: 7 cách ghép

[menu chính]
Chọn chức năng (1-6): 3
Mã giảm giá (nghìn đồng): 240
Mã 240: 3 cách ghép

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 5 in dạng sau (máy soạn đề, Python 3.13.18):

```plaintext
n | giải pháp 1 (ms) | giải pháp 2 (ms)
n=500 | 5.3 | 0.07
n=1000 | 21.7 | 0.11
n=2000 | 87.6 | 0.21
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Nhiều sản phẩm cùng giá.** Ba sản phẩm giá 120: mã 240 có 3 cách ghép (chọn 2 trong 3); mã 200 có 7 cách (3 × 2 cách ghép 120 với 80, thêm 150 + 50).

**Bẫy 2 — Không ghép một sản phẩm với chính nó.** Chỉ một sản phẩm giá 50: mã 100 có 0 cách.

**Bẫy 3 — Gian hàng rỗng, một sản phẩm.** Kết quả 0, không lỗi.

**Bẫy 4 — Hai giải pháp cùng kết quả.** Trên dữ liệu mẫu và 300 bộ ngẫu nhiên có nhiều giá trùng.

**Bẫy 5 — Gian hàng lớn.** Giải pháp 2 với 200.000 sản phẩm trong 2 giây, chỉ một vòng lặp; kết quả có thể lên tới hàng chục triệu.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Đề xuất hai giải pháp (ý tưởng, hình trên dữ liệu mẫu với mã 200, mã giả); với giải pháp 2: từ điển lưu gì, mỗi bước cộng thêm bao nhiêu và vì sao, tra trước hay ghi trước.
- Bảng chạy tay giải pháp 2 với mã 240 (giá đang xét, giá cần tìm, cộng thêm, từ điển sau bước).
- Bảng so sánh 5 tiêu chí (tốc độ, bộ nhớ, độ dễ đọc, dễ bảo trì, phù hợp bối cảnh) kèm số đo chức năng 5 trên máy bạn; Big-O hai giải pháp; tỉ lệ thời gian khi n gấp đôi; chọn giải pháp và giải thích.

**(2) Triển khai code**

- Viết các hàm trong `dem_cach_ghep.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session22_TH07`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-22-thuc-hanh-cli/bai-07 rồi chép các tệp vào kho: `dem_cach_ghep.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
