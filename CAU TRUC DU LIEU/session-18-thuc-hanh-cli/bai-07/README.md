# Hệ thống hợp nhất đơn flash sale từ hai máy chủ của Shopee

### 1. Bối cảnh & Vấn đề

![Kỹ sư Shopee theo dõi đơn flash sale đổ về từ hai máy chủ](minh_hoa.png)

*Kỹ sư Shopee theo dõi đơn flash sale đổ về từ hai máy chủ*

Khung giờ **flash sale** của **Shopee** nhận đơn trên hai máy chủ A và B. Mỗi máy chủ ghi đơn theo **thời điểm đặt**, nên danh sách của từng máy chủ luôn đã xếp. Khi hết giờ, hệ thống hợp nhất hai danh sách theo thời điểm để **phân bổ hàng** đúng thứ tự: ai đặt trước nhận trước; cùng thời điểm thì đơn của máy chủ A trước.

Bản đầu tiên nối hai danh sách rồi xếp lại bằng Merge sort. Kết quả đúng nhưng đội kỹ thuật nghi là **làm thừa việc** vì hai danh sách đã xếp sẵn. Cần **hai giải pháp cùng kết quả** `merge_v1`, `merge_v2`, đổi được giữa chừng, và **đo** để quyết định bằng số liệu.

Bạn xây dựng module **"Shopee Flash Sale Merge CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_servers()` cho hai máy chủ, mỗi đơn là `(thời điểm, mã đơn, số lượng)`. Hai hàm trả `(list mới, số phép so sánh)`; mỗi lần so thời điểm của hai đơn tính 1 phép.

**Chức năng 1 — Xem đơn của hai máy chủ.**

**Chức năng 2 — Chọn giải pháp** (menu phụ; chương trình bắt đầu với giải pháp 2).

**Chức năng 3 — Xem danh sách hợp nhất** và dòng `Giải pháp <g>: <n> đơn, <c> phép so sánh`.

**Chức năng 4 — Phân bổ hàng**: nhập số hàng trong kho; mỗi đơn theo thứ tự nhận `min(số lượng, hàng còn lại)`, in `<mã> nhận <k> sp` và `Giao cho <n> đơn`.

**Chức năng 5 — Đo** n = 2.000, 4.000, 8.000 đơn: thời gian và số phép so sánh của hai giải pháp.

**Chức năng 6 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `): `Giải pháp phải là 1 hoặc 2`, `Số hàng phải là số nguyên từ 1 đến 100000`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== SHOPEE - FLASH SALE 10:00 =====
1. Xem đơn của hai máy chủ
2. Chọn giải pháp hợp nhất
3. Xem danh sách đơn hợp nhất
4. Phân bổ hàng
5. Đo so sánh hai giải pháp
6. Thoát
Chọn chức năng (1-6): 1
Máy chủ A:
1. 10:00:01 | SP10001 | 2 sp
2. 10:00:03 | SP10004 | 1 sp
3. 10:00:03 | SP10005 | 3 sp
4. 10:00:07 | SP10008 | 1 sp
Máy chủ B:
1. 10:00:02 | SP10002 | 1 sp
2. 10:00:03 | SP10003 | 2 sp
3. 10:00:05 | SP10006 | 2 sp
4. 10:00:06 | SP10007 | 1 sp

[menu chính]
Chọn chức năng (1-6): 3
1. 10:00:01 | SP10001 | 2 sp
2. 10:00:02 | SP10002 | 1 sp
3. 10:00:03 | SP10004 | 1 sp
4. 10:00:03 | SP10005 | 3 sp
5. 10:00:03 | SP10003 | 2 sp
6. 10:00:05 | SP10006 | 2 sp
7. 10:00:06 | SP10007 | 1 sp
8. 10:00:07 | SP10008 | 1 sp
Giải pháp 2: 8 đơn, 7 phép so sánh

[menu chính]
Chọn chức năng (1-6): 2
1. Nối rồi Merge sort
2. Trộn hai danh sách đã xếp
Chọn giải pháp (1-2): 3
Lỗi: Giải pháp phải là 1 hoặc 2

[menu chính]
Chọn chức năng (1-6): 2
1. Nối rồi Merge sort
2. Trộn hai danh sách đã xếp
Chọn giải pháp (1-2): 1
Đang dùng giải pháp 1

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 5 in dạng sau (máy soạn đề, Python 3.13.18):

```plaintext
n | giải pháp 1 (ms) | giải pháp 2 (ms) | so sánh 1 | so sánh 2
2000 | 2.1 | 0.2 | 11795 | 1931
4000 | 4.2 | 0.4 | 25699 | 3971
8000 | 9.8 | 0.9 | 55451 | 7995
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Cùng thời điểm.** `SP10004`, `SP10005` (A) và `SP10003` (B) cùng 10:00:03: hai đơn của A trước. Giải pháp 1 chỉ giữ được quy định này nếu Merge sort **ổn định**.

**Bẫy 2 — Hai giải pháp cùng kết quả.** Trên 200 cặp máy chủ ngẫu nhiên, kể cả máy chủ rỗng.

**Bẫy 3 — Không sửa dữ liệu.** Hai máy chủ giữ nguyên; kết quả là list mới kể cả khi một máy chủ rỗng.

**Bẫy 4 — Hết hàng giữa một đơn.** Đơn cuối được giao nhận phần còn lại; các đơn sau không có trong kết quả.

**Bẫy 5 — Dữ liệu lớn.** Giải pháp 2 hợp nhất 200.000 đơn trong 2 giây, không xếp lại; cả module không dùng `sort()`, `sorted()`.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Đề xuất hai giải pháp (ý tưởng, hình hợp nhất 8 đơn mẫu, mã giả); số phép so sánh trên dữ liệu mẫu (15 và 7) và theo n.
- Vì sao giải pháp 1 vẫn giữ quy định "cùng thời điểm thì máy chủ A trước" (gợi ý: thứ tự nối và tính ổn định).
- Bảng so sánh 5 tiêu chí (tốc độ, bộ nhớ, độ dễ đọc, dễ bảo trì, phù hợp bối cảnh) kèm số đo chức năng 5 trên máy bạn; chọn giải pháp và giải thích; khi nào giải pháp 1 vẫn cần (gợi ý: máy chủ gửi dữ liệu chưa xếp).

**(2) Triển khai code**

- Viết các hàm trong `flash_sale.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 5 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session18_TH07`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-18-thuc-hanh-cli/bai-07 rồi chép các tệp vào kho: `flash_sale.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
