# Hệ thống ghép vé khứ hồi trong ngân sách của Bamboo Airways

### 1. Bối cảnh & Vấn đề

![Khách hàng Bamboo Airways tìm vé khứ hồi vừa ngân sách](minh_hoa.png)

*Khách hàng Bamboo Airways tìm vé khứ hồi vừa ngân sách*

Ô **"Khứ hồi tiết kiệm"** của **Bamboo Airways** nhận ngân sách của khách và gợi ý **một cặp vé đi Hà Nội - TP.HCM và về** có **tổng giá lớn nhất nhưng không vượt ngân sách**. Nhiều cặp cùng tổng thì chọn mã chuyến đi nhỏ hơn, rồi mã chuyến về nhỏ hơn (hàm `better` có sẵn).

Bản đầu tiên thử mọi cặp chuyến. Kết quả đúng, nhưng ngày lễ mỗi chiều có hàng nghìn chuyến nối (nhiều hạng vé, nhiều giờ bay) nên mỗi lượt tìm mất vài giây. Đội kỹ thuật cần **hai giải pháp cùng kết quả** `best_pair_v1`, `best_pair_v2`, đổi được giữa chừng, và **đo** để quyết định.

Bạn xây dựng module **"Bamboo Round Trip CLI"**.

### 2. Yêu cầu nghiệp vụ

`make_flights()` cho hai list `(mã chuyến, giá vé)` **chưa xếp**. Hai hàm trả `(mã đi, mã về, tổng)` hoặc `None`, không sửa hai list.

- **Chức năng 1 — Xem chuyến bay** hai chiều.

- **Chức năng 2 — Chọn giải pháp** (menu phụ; chương trình bắt đầu với giải pháp 2).

- **Chức năng 3 — Tìm cặp vé cho một ngân sách**: in `<ngân sách>: <mã đi> + <mã về> = <tổng>` hoặc `<ngân sách>: không có cặp vé nào`.

- **Chức năng 4 — Tìm cho nhiều ngân sách**: nhập `3000000; 1800000`, in một dòng cho mỗi ngân sách.

- **Chức năng 5 — Đo** n = 300, 600, 1.200 chuyến mỗi chiều, ngân sách 4.000.000.

- **Chức năng 6 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `): `Giải pháp phải là 1 hoặc 2`, `Ngân sách phải là số nguyên từ 1 đến 100000000`, `Ngân sách thứ <k>: <lỗi>`, `Chưa nhập ngân sách nào`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== BAMBOO AIRWAYS - VÉ KHỨ HỒI TRONG NGÂN SÁCH =====
1. Xem chuyến bay
2. Chọn giải pháp
3. Tìm cặp vé cho một ngân sách
4. Tìm cho nhiều ngân sách
5. Đo so sánh hai giải pháp
6. Thoát
Chọn chức năng (1-6): 1
Chiều đi:
QH201 | 1.290.000đ
QH203 | 1.590.000đ
QH205 | 990.000đ
QH207 | 2.190.000đ
QH209 | 1.590.000đ
Chiều về:
QH202 | 1.390.000đ
QH204 | 890.000đ
QH206 | 1.790.000đ
QH208 | 1.390.000đ
QH210 | 2.490.000đ

[menu chính]
Chọn chức năng (1-6): 3
Ngân sách: 3000000
3.000.000đ: QH203 + QH202 = 2.980.000đ

[menu chính]
Chọn chức năng (1-6): 2
1. Thử mọi cặp
2. Xếp chiều về + tìm nhị phân
Chọn giải pháp (1-2): 3
Lỗi: Giải pháp phải là 1 hoặc 2

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 5 in dạng sau (máy soạn đề, Python 3.13.18):

```plaintext
n | giải pháp 1 (ms) | giải pháp 2 (ms)
300 | 5.1 | 0.2
600 | 18.7 | 0.4
1200 | 81.3 | 0.8
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Nhiều cặp cùng tổng.** Ngân sách 3.000.000: bốn cặp cùng tổng 2.980.000; kết quả là `QH203 + QH202` ở cả hai giải pháp.

**Bẫy 2 — Đúng bằng ngân sách.** 1.880.000 vẫn ghép được `QH205 + QH204`; 1.879.999 thì không có cặp nào.

**Bẫy 3 — Không có cặp.** Ngân sách quá nhỏ hoặc một chiều không có chuyến: `None`, không lỗi chỉ số.

**Bẫy 4 — Hai giải pháp cùng kết quả.** Trên 300 bộ chuyến ngẫu nhiên có nhiều giá trùng.

**Bẫy 5 — Ngày lễ.** Giải pháp 2 với 20.000 chuyến mỗi chiều trong 2 giây; không thử mọi cặp, không sửa dữ liệu đầu vào.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Đề xuất hai giải pháp (ý tưởng, hình trên dữ liệu mẫu với ngân sách 3.000.000, mã giả); với giải pháp 2, vì sao chỉ cần xếp một chiều và với mỗi chuyến đi chỉ cần **một** chuyến về.
- Cách giải pháp 2 giữ quy tắc cùng tổng (cùng giá về thì lấy mã nhỏ nhất); chạy tay `bisect` cho chuyến `QH203`.
- Bảng so sánh 5 tiêu chí (tốc độ, bộ nhớ, độ dễ đọc, dễ bảo trì, phù hợp bối cảnh) kèm số đo chức năng 5 trên máy bạn; Big-O hai giải pháp; chọn giải pháp và giải thích.

**(2) Triển khai code**

- Viết các hàm trong `ve_khu_hoi.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 5 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session20_TH07`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-20-thuc-hanh-cli/bai-07 rồi chép các tệp vào kho: `ve_khu_hoi.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
