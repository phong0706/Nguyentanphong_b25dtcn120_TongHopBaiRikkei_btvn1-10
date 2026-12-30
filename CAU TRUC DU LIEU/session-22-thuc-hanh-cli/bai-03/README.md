# Hệ thống xem khung giờ đông chuyến của ứng dụng gọi xe Be

### 1. Bối cảnh & Vấn đề

![Điều phối viên Be xem khung giờ đông chuyến để điều thêm tài xế](minh_hoa.png)

*Điều phối viên Be xem khung giờ đông chuyến để điều thêm tài xế*

Đội điều phối của ứng dụng gọi xe **Be** dựa vào **số chuyến theo từng giờ** để quyết định khung giờ nào cần thưởng thêm cho tài xế. Câu hỏi quen thuộc: "ba giờ liên tiếp nào đông nhất?", "sáu giờ liên tiếp nào vắng nhất để bảo trì hệ thống?".

Bản cũ **cộng lại từng khung**: với mỗi giờ bắt đầu, cộng `k` số. Dữ liệu một ngày thì nhanh, nhưng khi phân tích cả năm của mọi quận (300.000 giờ) với khung 100.000 giờ, chương trình chạy hàng giờ. Bản cũ còn có lỗi: hai khung bằng nhau thì báo khung **muộn hơn**, trong khi đội điều phối cần khung sớm hơn để kịp chuẩn bị. Yêu cầu mới: dùng **cửa sổ trượt** (Session 21).

Bạn xây dựng **"Be Peak Hours CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_trips()` gồm 24 số: số chuyến của giờ 0 đến giờ 23. Một **khung `k` giờ** bắt đầu ở giờ `s` gồm các giờ `s` đến `s + k - 1`, in dạng `<s>h-<s + k - 1>h`. `check_window` có sẵn.

- **Chức năng 1 — Xem số chuyến từng giờ**: `<giờ>h: <số> chuyến`, cuối cùng `Có <n> giờ`.

- **Chức năng 2 — Khung giờ đông nhất**: nhập `k`, in `Đông nhất: <khung>, <tổng> chuyến`.

- **Chức năng 3 — Khung giờ vắng nhất**: in `Vắng nhất: <khung>, <tổng> chuyến`.

- **Chức năng 4 — Trung bình trượt**: in `Trung bình trượt <k> giờ (<m> khung): <các giá trị, 1 chữ số thập phân, cách nhau một dấu cách>`.

- **Chức năng 5 — Thoát**: in `Tạm biệt!`.

Thông báo lỗi (in sau `Lỗi: `): `Số giờ phải là số nguyên từ 1 đến <n>`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== BE - KHUNG GIỜ ĐÔNG CHUYẾN =====
1. Xem số chuyến từng giờ
2. Khung giờ đông nhất
3. Khung giờ vắng nhất
4. Trung bình trượt
5. Thoát
Chọn chức năng (1-5): 1
0h: 40 chuyến
1h: 25 chuyến
2h: 15 chuyến
3h: 10 chuyến
4h: 20 chuyến
5h: 60 chuyến
6h: 180 chuyến
7h: 420 chuyến
8h: 510 chuyến
9h: 300 chuyến
10h: 220 chuyến
11h: 260 chuyến
12h: 340 chuyến
13h: 280 chuyến
14h: 210 chuyến
15h: 230 chuyến
16h: 310 chuyến
17h: 480 chuyến
18h: 510 chuyến
19h: 420 chuyến
20h: 300 chuyến
21h: 210 chuyến
22h: 130 chuyến
23h: 70 chuyến
Có 24 giờ

[menu chính]
Chọn chức năng (1-5): 2
Số giờ của khung: 3
Đông nhất: 17h-19h, 1410 chuyến

[menu chính]
Chọn chức năng (1-5): 2
Số giờ của khung: 1
Đông nhất: 8h-8h, 510 chuyến

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Bằng nhau chọn khung sớm nhất.** Với `k = 1`, giờ 8 và giờ 18 cùng có 510 chuyến: kết quả là `8h-8h`.

**Bẫy 2 — Khung một giờ, khung cả ngày.** `k = 1` cho 24 khung; `k = 24` cho đúng một khung `0h-23h`.

**Bẫy 3 — Số giờ không hợp lệ.** 0, 25, chữ: báo lỗi ở chương trình; các hàm nghiệp vụ nhận `k` không hợp lệ thì trả list rỗng hoặc `None`, không lỗi chỉ số.

**Bẫy 4 — Không đổi dữ liệu gốc.** List số chuyến giữ nguyên sau mọi chức năng.

**Bẫy 5 — Dữ liệu lớn.** 300.000 giờ, khung 100.000 giờ trong 2 giây: mỗi bước chỉ thêm một giờ và bỏ một giờ.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Các bước của `window_sums` (B1, B2, …) và lưu đồ; bảng chạy tay với `k = 3` cho năm khung đầu (giờ thêm vào, giờ bỏ ra, tổng mới).
- Số khung khi có `n` giờ và khung `k` giờ; vì sao `k` lớn hơn `n` thì không có khung nào.
- Trong `busiest`, dùng `>` hay `>=` để giữ khung sớm nhất khi bằng nhau; giải thích bằng ví dụ giờ 8 và giờ 18.
- Số phép cộng của bản cũ và bản mới với n = 300.000, k = 100.000; Big-O hai cách.

**(2) Triển khai code**

- Viết các hàm trong `chuyen_theo_gio.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session22_TH03`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-22-thuc-hanh-cli/bai-03 rồi chép các tệp vào kho: `chuyen_theo_gio.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
