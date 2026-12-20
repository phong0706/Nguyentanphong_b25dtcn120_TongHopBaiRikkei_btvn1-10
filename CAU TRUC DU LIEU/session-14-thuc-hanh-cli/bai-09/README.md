# Tối ưu báo cáo khách hàng giao dịch nhiều lần của VPBank

### 1. Bối cảnh & Vấn đề

![Chuyên viên VPBank chờ báo cáo giao dịch cuối ngày](minh_hoa.png)

*Chuyên viên VPBank chờ báo cáo giao dịch cuối ngày*

Bộ phận phòng chống rửa tiền của **VPBank** cần mỗi cuối ngày một báo cáo: **khách có từ k giao dịch hợp lệ trở lên** (số tiền lớn hơn 0), kèm số giao dịch và tổng tiền, theo thứ tự khách xuất hiện lần đầu. Mã khách trong dữ liệu có thể viết thường hoặc có khoảng trắng; giao dịch lỗi (số tiền 0 hoặc âm) không được tính nhưng khách vẫn giữ vị trí theo lần xuất hiện đầu.

Hàm `report_slow` (có sẵn) cho kết quả đúng và đã được bộ phận kiểm toán duyệt, nhưng với vài trăm nghìn giao dịch mỗi ngày nó chạy nhiều giờ. Nhiệm vụ: viết `report_fast` cho **đúng y hệt** kết quả và thông báo lỗi của bản cũ, chỉ trong một lượt qua dữ liệu (Session 13: dict đếm, `setdefault`).

Bạn xây dựng module **"VPBank Frequent Customer Report CLI"**.

### 2. Yêu cầu nghiệp vụ

`make_transactions()`, `report_slow`, `workload` có sẵn. Ngưỡng `k` là số nguyên từ 1; sai báo `Ngưỡng phải là số nguyên từ 1 trở lên`.

**Chức năng 1 — Xem số giao dịch.**

**Chức năng 2 — Thêm giao dịch** (mã `KH` và 2 đến 6 chữ số, không phân biệt hoa thường; số tiền nguyên dương).

**Chức năng 3 — Báo cáo** bằng bản mới: mỗi khách một dòng `<mã>: <số> giao dịch, <tiền>đ`, hoặc `Không có khách nào đạt ngưỡng.`

**Chức năng 4 — Đo** bản cũ và bản mới với n = 2.000, 4.000, 8.000.

**Chức năng 5 — Thoát.**

Thông báo lỗi khác: `Mã khách phải là KH và 2 đến 6 chữ số`, `Số tiền phải là số nguyên dương`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== VPBANK - BÁO CÁO GIAO DỊCH =====
1. Xem số giao dịch
2. Thêm giao dịch
3. Báo cáo khách giao dịch nhiều lần
4. Đo bản cũ và bản mới
5. Thoát
Chọn chức năng (1-5): 1
Đang có 10 giao dịch.

[menu chính]
Chọn chức năng (1-5): 3
Ngưỡng số giao dịch: 2
KH01: 3 giao dịch, 1.000.000đ
KH02: 3 giao dịch, 270.000đ

[menu chính]
Chọn chức năng (1-5): 3
Ngưỡng số giao dịch: 0
Lỗi: Ngưỡng phải là số nguyên từ 1 trở lên

[menu chính]
Chọn chức năng (1-5): 2
Mã khách: kh03
Số tiền: 100000
Đã thêm giao dịch của KH03.

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 4 in dạng sau (máy soạn đề, Python 3.13):

```plaintext
n | bản cũ (ms) | bản mới (ms)
2000 | 65.1 | 0.43
4000 | 256.8 | 1.0
8000 | 1077.5 | 1.55
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Khớp bản cũ.** Cùng kết quả trên dữ liệu mẫu và trên 300 bộ ngẫu nhiên (có mã viết khác kiểu, số tiền âm, 0).

**Bẫy 2 — Giao dịch lỗi đứng đầu.** `KH03` có giao dịch đầu bằng 0: vẫn giữ vị trí thứ ba trong báo cáo khi đạt ngưỡng.

**Bẫy 3 — Ngưỡng sai.** 0, âm, số thực, chuỗi: cùng thông báo với bản cũ.

**Bẫy 4 — Ràng buộc bản mới.** Không gọi `report_slow`, không duyệt lại dữ liệu cho từng khách.

**Bẫy 5 — Ngày lớn.** 400.000 giao dịch của 100.000 khách trong 2 giây.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Phân tích `report_slow`: số phép so sánh theo n giao dịch và m khách (hai chỗ duyệt), Big-O; vì sao `code not in customers` cũng tốn kém.
- Thiết kế `report_fast` (cấu trúc phụ sau mỗi giao dịch mẫu), Big-O; bảng số đo chức năng 4 trên máy bạn.

**(3) Nghiên cứu mở rộng (mục cuối `PHAN_TICH.md`, được hỏi AI, phải ghi nguồn)**

- Tìm hiểu `collections.Counter` (`most_common`) và `collections.defaultdict` (Session 13 chỉ nhắc tên).
- Tạo `nghien_cuu.py`: viết lại `report_fast` bằng `defaultdict`, đếm bằng `Counter`, kiểm tra kết quả bằng nhau, đo thời gian ba cách với 400.000 giao dịch, in 3 khách nhiều giao dịch nhất.

**(2) Triển khai code**

- Viết các hàm trong `bao_cao_giao_dich.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 5 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session14_TH09`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-14-thuc-hanh-cli/bai-09 rồi chép các tệp vào kho: `bao_cao_giao_dich.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu.
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
