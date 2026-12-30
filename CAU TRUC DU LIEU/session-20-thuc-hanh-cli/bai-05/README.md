# Hệ thống tra sao kê theo khoảng ngày của BIDV

### 1. Bối cảnh & Vấn đề

![Khách hàng BIDV tra sao kê theo khoảng ngày trên ứng dụng](minh_hoa.png)

*Khách hàng BIDV tra sao kê theo khoảng ngày trên ứng dụng*

Ứng dụng **BIDV SmartBanking** cho khách tra sao kê "từ ngày … đến ngày …". Sổ giao dịch của mỗi tài khoản **luôn xếp theo ngày**; trong cùng ngày, giao dịch giữ thứ tự phát sinh.

Bản cũ `period_scan` (có sẵn) duyệt cả sổ ở mỗi lần tra. Tài khoản doanh nghiệp có hàng trăm nghìn giao dịch nên màn hình sao kê chậm hẳn. Đội kỹ thuật muốn tìm **hai mốc của khoảng ngày bằng `bisect`** (Session 19) trên list ngày song song `dates`, rồi lấy lát cắt; ngày đầu và ngày cuối của khoảng **đều được tính**. Trước khi thay, cần **đo** để thấy chênh lệch thật.

Bạn xây dựng module **"BIDV Statement CLI"**.

### 2. Yêu cầu nghiệp vụ

Lớp `Statement` giữ `rows` (bộ `(ngày, mã, số tiền, nội dung)`) và `dates` (ngày tương ứng); hai list luôn khớp nhau và luôn xếp theo ngày. Số tiền âm là tiền ra. Mã mới là `GD` và 4 chữ số, tăng dần.

- **Chức năng 1 — Xem sao kê.**

- **Chức năng 2 — Thêm giao dịch** (ngày, số tiền nguyên khác 0 từ -500.000.000 đến 500.000.000, nội dung 1 đến 30 ký tự): cùng ngày thì đứng sau các giao dịch đã có; in `Đã thêm <mã> ở vị trí <i>` (từ 0).

- **Chức năng 3 — Tra theo khoảng ngày**: in các giao dịch và `Có <k> giao dịch | tiền vào <…> | tiền ra <…>`.

- **Chức năng 4 — Đo so sánh**: sổ giả n = 20.000, 40.000, 80.000 giao dịch, cùng 200 khoảng ngày ngẫu nhiên; in thời gian của `period_scan` và của `bounds`.

- **Chức năng 5 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `): `Ngày phải có dạng YYYY-MM-DD`, `Khoảng ngày không hợp lệ: <từ> - <đến>`, `Số tiền phải là số nguyên khác 0, từ -500000000 đến 500000000`, `Nội dung phải có từ 1 đến 30 ký tự`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== BIDV - SAO KÊ TÀI KHOẢN =====
1. Xem sao kê
2. Thêm giao dịch
3. Tra giao dịch theo khoảng ngày
4. Đo so sánh hai cách tra
5. Thoát
Chọn chức năng (1-5): 1
2026-12-01 | GD0001 | 15.000.000đ | Nhận lương
2026-12-01 | GD0002 | -350.000đ | Thanh toán điện
2026-12-03 | GD0003 | -1.200.000đ | Chuyển khoản
2026-12-05 | GD0004 | -89.000đ | Mua sắm online
2026-12-05 | GD0005 | 2.000.000đ | Nhận chuyển khoản
2026-12-05 | GD0006 | -45.000đ | Cà phê
2026-12-08 | GD0007 | -5.000.000đ | Gửi tiết kiệm
2026-12-10 | GD0008 | -150.000đ | Nạp điện thoại

[menu chính]
Chọn chức năng (1-5): 2
Ngày (YYYY-MM-DD): 2026-12-05
Số tiền (âm là tiền ra): -120000
Nội dung: Ăn trưa
Đã thêm GD0009 ở vị trí 6

[menu chính]
Chọn chức năng (1-5): 2
Ngày (YYYY-MM-DD): 2026-12-05
Số tiền (âm là tiền ra): 1.5
Nội dung: Lỗi
Lỗi: Số tiền phải là số nguyên khác 0, từ -500000000 đến 500000000

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 4 in dạng sau (máy soạn đề, Python 3.13.18):

```plaintext
n | duyệt cả sổ (ms) | bisect (ms)
20000 | 229.1 | 0.47
40000 | 501.8 | 0.44
80000 | 1108.5 | 0.76
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Nhiều giao dịch cùng ngày ở hai đầu.** Khoảng 2026-12-01 đến 2026-12-05 có đủ 6 giao dịch, gồm cả hai giao dịch ngày 01 và ba giao dịch ngày 05.

**Bẫy 2 — Khoảng không có giao dịch.** Ngày 06 đến 07, hoặc cả tháng 11: `Có 0 giao dịch`, tổng 0đ; sổ rỗng cũng vậy.

**Bẫy 3 — Khoảng ngược, ngày sai.** Báo lỗi, không in giao dịch nào.

**Bẫy 4 — Thêm giao dịch ngày cũ.** Chèn đúng chỗ, sau các giao dịch cùng ngày; `dates` luôn khớp `rows`; lỗi thì không thêm và không tăng số mã.

**Bẫy 5 — Tài khoản doanh nghiệp.** 20.000 lần tra trên 200.000 giao dịch trong 2 giây; `bounds` không dùng `for`, `while`.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Chọn `bisect_left`/`bisect_right` cho ngày đầu, ngày cuối của khoảng và cho vị trí thêm giao dịch; bảng hai mốc của các khoảng trong Bẫy 1 và 2.
- Vì sao cần list `dates` riêng thay vì tìm thẳng trên `rows`; cái giá phải trả khi thêm giao dịch.
- Bảng số đo chức năng 4 trên máy bạn (ghi phiên bản Python); Big-O của `period_scan` và `bounds`; nhận xét khi n gấp đôi.

**(2) Triển khai code**

- Viết các hàm trong `sao_ke.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session20_TH05`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-20-thuc-hanh-cli/bai-05 rồi chép các tệp vào kho: `sao_ke.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
