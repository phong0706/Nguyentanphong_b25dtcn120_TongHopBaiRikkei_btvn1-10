# Hệ thống theo dõi điện tiêu thụ theo ngày của EVN

### 1. Bối cảnh & Vấn đề

![Khách hàng EVN xem điện tiêu thụ theo từng kỳ trên ứng dụng](minh_hoa.png)

*Khách hàng EVN xem điện tiêu thụ theo từng kỳ trên ứng dụng*

Công tơ điện tử của **EVN** ghi số kWh tiêu thụ **mỗi ngày**. Ứng dụng chăm sóc khách hàng cho phép hỏi: "từ ngày 11 đến 13 dùng bao nhiêu?", "so với ba ngày liền trước tăng hay giảm?", "ba ngày liên tiếp nào dùng nhiều nhất?".

Bản cũ trả lời mỗi câu bằng cách **cộng lại từng ngày**. Với dữ liệu nhiều năm của cả một trạm (300.000 dòng), màn hình quay mãi. Yêu cầu mới: dựng **mảng cộng dồn** một lần (Session 21, Lesson 04); mọi câu hỏi về một kỳ chỉ là **một phép trừ**.

Bạn xây dựng **"EVN Daily Usage CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_usage()` gồm 20 số kWh. **Ngày tính từ 1**, khoảng ngày gồm cả hai đầu. `check_int` có sẵn.

- **Chức năng 1 — Xem chỉ số từng ngày**, cuối cùng `Có <n> ngày, tổng <t> kWh`.

- **Chức năng 2 — Tổng điện trong khoảng ngày**: `Ngày <a> đến <b>: <t> kWh`.

- **Chức năng 3 — So với kỳ liền trước** (kỳ có cùng số ngày, kết thúc ngay trước ngày `a`): `Ngày <a> đến <b>: <t> kWh, kỳ trước <p> kWh, chênh <+d hoặc -d> kWh`; kỳ trước không đủ ngày: `Ngày <a> đến <b>: <t> kWh, chưa đủ dữ liệu kỳ trước`.

- **Chức năng 4 — Kỳ dùng nhiều điện nhất**: nhập số ngày `k`, in `Kỳ <k> ngày dùng nhiều nhất: ngày <s> đến <e>, <t> kWh`.

- **Chức năng 5 — Các kỳ vượt ngưỡng**: nhập `k` và ngưỡng, in `Có <m> kỳ <k> ngày vượt <ngưỡng> kWh, bắt đầu từ ngày: <các ngày>` hoặc `Không có kỳ <k> ngày nào vượt <ngưỡng> kWh`.

- **Chức năng 6 — Thoát**: `Tạm biệt!`.

Thông báo lỗi (in sau `Lỗi: `): `Ngày phải là số nguyên từ 1 đến <n>`, `Số ngày phải là số nguyên từ 1 đến <n>`, `Ngưỡng phải là số nguyên từ 0 đến 1000000`, `Khoảng ngày không hợp lệ: <a> - <b>`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== EVN - ĐIỆN TIÊU THỤ THEO NGÀY =====
1. Xem chỉ số từng ngày
2. Tổng điện trong khoảng ngày
3. So với kỳ liền trước
4. Kỳ dùng nhiều điện nhất
5. Các kỳ vượt ngưỡng
6. Thoát
Chọn chức năng (1-6): 1
Ngày 1: 8 kWh
Ngày 2: 7 kWh
Ngày 3: 9 kWh
Ngày 4: 12 kWh
Ngày 5: 15 kWh
Ngày 6: 14 kWh
Ngày 7: 9 kWh
Ngày 8: 8 kWh
Ngày 9: 8 kWh
Ngày 10: 11 kWh
Ngày 11: 18 kWh
Ngày 12: 21 kWh
Ngày 13: 19 kWh
Ngày 14: 10 kWh
Ngày 15: 9 kWh
Ngày 16: 7 kWh
Ngày 17: 8 kWh
Ngày 18: 16 kWh
Ngày 19: 20 kWh
Ngày 20: 17 kWh
Có 20 ngày, tổng 246 kWh

[menu chính]
Chọn chức năng (1-6): 2
Từ ngày: 11
Đến ngày: 13
Ngày 11 đến 13: 58 kWh

[menu chính]
Chọn chức năng (1-6): 3
Từ ngày: 11
Đến ngày: 13
Ngày 11 đến 13: 58 kWh, kỳ trước 27 kWh, chênh +31 kWh

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Kỳ trước vừa đủ, không đủ.** Kỳ 4 đến 6 có kỳ trước là ngày 1 đến 3 (vừa đủ); kỳ 3 đến 5 cần cả "ngày 0" nên chưa đủ dữ liệu.

**Bẫy 2 — Chênh lệch có dấu.** Tăng in `+31`, giảm in `-1`, bằng nhau in `+0`.

**Bẫy 3 — Bằng nhau chọn kỳ sớm nhất; vượt là lớn hơn hẳn.** Kỳ bắt đầu ngày 10 có tổng đúng 50 kWh: không vượt ngưỡng 50.

**Bẫy 4 — Số ngày của kỳ.** `k` bằng cả dữ liệu cho đúng một kỳ; `k` không hợp lệ: hàm trả `None` hoặc list rỗng.

**Bẫy 5 — Dữ liệu lớn.** 300.000 ngày, kỳ 100.000 ngày trong 2 giây; `usage_between`, `compare_previous` không có vòng lặp.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Bảng mảng cộng dồn của 20 ngày mẫu; công thức tổng một kỳ; công thức hai ô của kỳ liền trước và điều kiện "đủ ngày" (chạy tay ba kỳ ở Bẫy 1 và kỳ 11 đến 13).
- Kỳ `k` ngày bắt đầu ở ngày `s` ứng với hai ô nào; `s` chạy từ đâu đến đâu; có bao nhiêu kỳ.
- So sánh hai cách làm chức năng 4: cửa sổ trượt cộng trừ và phép trừ trên mảng cộng dồn (số phép tính, bộ nhớ phụ); Big-O từng chức năng theo cách cũ và cách mới.

**(2) Triển khai code**

- Viết các hàm trong `dien_nang.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session22_TH06`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-22-thuc-hanh-cli/bai-06 rồi chép các tệp vào kho: `dien_nang.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
