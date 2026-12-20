# Hệ thống bảng giao dịch lớn trong ngày của MB Bank

### 1. Bối cảnh & Vấn đề

![Chuyên viên giám sát MB Bank theo dõi bảng giao dịch lớn trong ngày](minh_hoa.png)

*Chuyên viên giám sát MB Bank theo dõi bảng giao dịch lớn trong ngày*

Bộ phận giám sát của **MB Bank** theo dõi bảng **giao dịch lớn trong ngày**: số tiền giảm dần; cùng số tiền thì giao dịch sớm hơn trước; vẫn bằng thì mã nhỏ hơn trước. Mỗi giao dịch mới phải hiện ngay hạng của nó. Lớp `SlowLedger` (có sẵn) chạy đúng nhưng ghi vài trăm giao dịch đã mất vài giây; vào cuối tháng, bảng có hàng chục nghìn giao dịch và màn hình đứng hình.

Bạn phải viết lại thành lớp `Ledger` **cùng giao diện, cùng kết quả, cùng thông báo lỗi** với `SlowLedger`, nhưng nhanh hơn nhiều, rồi đo để chứng minh.

Bạn xây dựng module **"MB Bank Large Transactions CLI"**.

### 2. Yêu cầu nghiệp vụ

`check_tx`, `SlowLedger`, `make_ledger` có sẵn (đọc kỹ `SlowLedger` để biết chính xác kết quả và lỗi). Giao diện: `add(code, amount, time)` trả hạng; `top(k)` trả k giao dịch đầu bảng; `remove(code)` trả số tiền.

**Chức năng 1 — Ghi giao dịch** (`Đã ghi, đứng hạng <k>`).

**Chức năng 2 — Xem k giao dịch lớn nhất** (`1. GD0002 | 980000000 đ | 09:16:30`).

**Chức năng 3 — Hủy giao dịch** (`Đã hủy, số tiền <tiền> đ`).

**Chức năng 4 — Đo** bản cũ và bản mới khi ghi n = 100, 200, 400 giao dịch.

**Chức năng 5 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `): đúng như `SlowLedger` và `check_tx`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== MB BANK - GIAO DỊCH LỚN TRONG NGÀY =====
1. Ghi giao dịch
2. Xem k giao dịch lớn nhất
3. Hủy giao dịch
4. Đo bản cũ và bản mới
5. Thoát
Chọn chức năng (1-5): 1
Mã giao dịch: gd0005
Số tiền (đồng): 150000000
Giờ (HH:MM:SS): 08:59:59
Đã ghi, đứng hạng 3

[menu chính]
Chọn chức năng (1-5): 1
Mã giao dịch: GD0001
Số tiền (đồng): 5000
Giờ (HH:MM:SS): 11:00:00
Lỗi: Mã giao dịch đã có: GD0001

[menu chính]
Chọn chức năng (1-5): 1
Mã giao dịch: GD0006
Số tiền (đồng): 500
Giờ (HH:MM:SS): 11:00:00
Lỗi: Số tiền phải là số nguyên từ 1000 đến 2000000000

[menu chính]
Chọn chức năng (1-5): 1
Mã giao dịch: GD0007
Số tiền (đồng): 3000000
Giờ (HH:MM:SS): 7:30:00
Lỗi: Giờ phải có dạng HH:MM:SS

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 4 in dạng sau (máy soạn đề, Python 3.13.18):

```plaintext
n | bản cũ (ms) | bản mới (ms)
100 | 21.9 | 0.5
200 | 172.9 | 1.4
400 | 1284.2 | 5.2
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Ba khóa xếp.** `GD0005` (150 triệu, 08:59:59) ghi sau nhưng đứng hạng 3, trước `GD0001` cùng tiền nhưng muộn hơn.

**Bẫy 2 — Cùng kết quả và lỗi.** 150 chuỗi thao tác ngẫu nhiên (cả dữ liệu sai, mã trùng, hủy mã không có, k sai) cho đúng như `SlowLedger`.

**Bẫy 3 — Hủy rồi ghi lại.** Mã đã hủy được ghi lại; mã chưa hủy vẫn báo trùng.

**Bẫy 4 — Dữ liệu lớn.** `Ledger` ghi 5.000 giao dịch trong 3 giây (bản cũ mất hàng giờ); không dùng `sort()`, `sorted()`, không gọi lại `SlowLedger`.

**Bẫy 5 — Nhập sai.** Số tiền, giờ, k sai; menu sai.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Đọc `SlowLedger`: số phép so sánh của một lần `add` khi bảng có n giao dịch, và của n lần `add` liên tiếp. Vì sao chậm?
- Thiết kế `Ledger`: lưu gì, mỗi thao tác làm gì, Big-O; vì sao kết quả chắc chắn giống bản cũ (cùng thứ tự, cùng lỗi, cùng thứ tự kiểm tra lỗi).
- Bảng số đo chức năng 4 trên máy bạn (ghi phiên bản Python): n gấp đôi thì mỗi bản tăng mấy lần?
- **Nghiên cứu mở rộng (AI-1):** tìm hiểu `bisect.insort` (tìm kiếm nhị phân học ở Session 19) và tham số `key` của nó; tạo thêm tệp `nghien_cuu.py` (nộp cùng bài) đo thêm cách dùng `bisect.insort`; ghi nguồn đã đọc.

**(2) Triển khai code**

- Viết các hàm trong `giao_dich_lon.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session16_TH09`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-16-thuc-hanh-cli/bai-09 rồi chép các tệp vào kho: `giao_dich_lon.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 cho phần sửa và viết mã; AI-1 cho phần nghiên cứu mở rộng (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
