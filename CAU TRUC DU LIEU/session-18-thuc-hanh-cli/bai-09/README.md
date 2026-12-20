# Hệ thống sổ giao dịch QR theo lô của VNPAY

### 1. Bối cảnh & Vấn đề

![Chuyên viên đối soát VNPAY nhận các lô giao dịch QR từ máy bán hàng](minh_hoa.png)

*Chuyên viên đối soát VNPAY nhận các lô giao dịch QR từ máy bán hàng*

Máy bán hàng của các cửa hàng dùng **VNPAY-QR** gửi giao dịch về trung tâm theo **lô** vài chục đến vài trăm giao dịch, thứ tự trong lô lộn xộn. Sổ giao dịch của trung tâm phải luôn **theo giờ tăng dần, cùng giờ thì mã nhỏ trước** để chuyên viên đối soát tra theo khung giờ.

Bản cũ `SlowBook` (có sẵn, đúng) nối lô vào sổ rồi **xếp lại cả sổ bằng Selection sort** sau mỗi lô: cuối ngày sổ có hàng chục nghìn giao dịch và mỗi lô mất hàng phút. Đội kỹ thuật yêu cầu viết lại **`Book`** cùng giao diện, **cùng kết quả và cùng thông báo lỗi**, nhưng chỉ xếp riêng lô mới rồi **trộn** vào sổ đã xếp (Session 17).

Bạn xây dựng module **"VNPAY QR Ledger CLI"**.

### 2. Yêu cầu nghiệp vụ

`check_tx`, `parse_batch`, `SlowBook`, `make_rows` có sẵn. Một lô là chuỗi `mã giờ tiền; mã giờ tiền; ...` (bỏ phần rỗng). Mã dạng `QR` và 4 chữ số, không trùng với sổ và trong lô; giờ `HH:MM:SS`; số tiền 1.000 đến 500.000.000. Lỗi đầu tiên làm hỏng cả lô (không thêm giao dịch nào).

**Chức năng 1 — Xem sổ** và dòng `Tổng <n> giao dịch, <tiền> đ`.

**Chức năng 2 — Nhận một lô** (in `Đã nhận <k> giao dịch`).

**Chức năng 3 — Xem giao dịch trong khung giờ** (tính cả hai đầu; rỗng thì in `Không có giao dịch trong khung giờ này`).

**Chức năng 4 — Đo** bản cũ và bản mới: sổ n = 500, 1.000, 2.000 giao dịch, thêm 5 lô 100 giao dịch.

**Chức năng 5 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `): `Giao dịch thứ <k>: <lỗi>` với `<lỗi>` là `phải gồm mã, giờ và số tiền`, `mã phải có dạng QR và 4 chữ số`, `giờ phải có dạng HH:MM:SS`, `số tiền phải là số nguyên từ 1000 đến 500000000`, `mã đã có: <mã>`; `Lô không có giao dịch nào`; `Giờ bắt đầu không được muộn hơn giờ kết thúc`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== VNPAY - SỔ GIAO DỊCH QR =====
1. Xem sổ giao dịch
2. Nhận một lô giao dịch
3. Xem giao dịch trong khung giờ
4. Đo bản cũ và bản mới
5. Thoát
Chọn chức năng (1-5): 1
1. 08:00:05 | QR1003 | 150000 đ
2. 08:00:05 | QR1007 | 89000 đ
3. 08:02:40 | QR1001 | 1200000 đ
4. 08:05:00 | QR1002 | 45000 đ
5. 08:09:30 | QR1005 | 320000 đ
Tổng 5 giao dịch, 1804000 đ

[menu chính]
Chọn chức năng (1-5): 2
Lô (mã giờ tiền; ...): qr1010 08:01:00 50000; QR1004 08:00:05 70000
Đã nhận 2 giao dịch

[menu chính]
Chọn chức năng (1-5): 2
Lô (mã giờ tiền; ...): QR1011 10:00:00 5000; QR1003 10:00:01 5000
Lỗi: Giao dịch thứ 2: mã đã có: QR1003

[menu chính]
Chọn chức năng (1-5): 2
Lô (mã giờ tiền; ...): QR1012 10:00:00 500
Lỗi: Giao dịch thứ 1: số tiền phải là số nguyên từ 1000 đến 500000000

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 4 in dạng sau (máy soạn đề, Python 3.13.18):

```plaintext
n | bản cũ (ms) | bản mới (ms)
500 | 125.3 | 1.7
1000 | 335.2 | 2.1
2000 | 1063.8 | 3.3
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Cùng giờ.** `QR1004` đến sau nhưng đứng giữa `QR1003` và `QR1007` cùng 08:00:05 (mã nhỏ trước).

**Bẫy 2 — Cùng kết quả và lỗi.** 100 chuỗi lô ngẫu nhiên (cả lô hỏng, mã trùng trong lô, lô rỗng) cho đúng như `SlowBook`.

**Bẫy 3 — Lô hỏng.** Một giao dịch sai làm hỏng cả lô; sổ không đổi.

**Bẫy 4 — Dữ liệu lớn.** `Book` nhận 40 lô × 200 giao dịch trong 3 giây; không dùng `sort()`, `sorted()`, không gọi `SlowBook`.

**Bẫy 5 — Khung giờ.** Khung giờ ngược, khung giờ không có giao dịch, khung giờ chỉ một giây.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Đọc `SlowBook.add_batch`: số phép so sánh của một lô khi sổ có n giao dịch; vì sao chậm.
- Thiết kế `Book`: lưu gì, mỗi thao tác làm gì, Big-O O(n + b log b) cho một lô b giao dịch; vì sao kết quả chắc chắn giống bản cũ.
- Bảng số đo chức năng 4 trên máy bạn (ghi phiên bản Python): n gấp đôi thì mỗi bản tăng mấy lần?
- **Nghiên cứu mở rộng (AI-1):** tìm hiểu vì sao `sorted()` của Python (Timsort) chạy rất nhanh trên dữ liệu gồm vài đoạn đã xếp (khái niệm *run*); tạo thêm tệp `nghien_cuu.py` (nộp cùng bài) đo cách "nối lô vào sổ rồi gọi `sorted`" so với `Book`; ghi nguồn đã đọc.

**(2) Triển khai code**

- Viết các hàm trong `so_giao_dich.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session18_TH09`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-18-thuc-hanh-cli/bai-09 rồi chép các tệp vào kho: `so_giao_dich.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 cho phần sửa và viết mã; AI-1 cho phần nghiên cứu mở rộng (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
