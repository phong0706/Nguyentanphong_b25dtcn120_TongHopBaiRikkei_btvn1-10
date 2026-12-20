# Tối ưu phát hiện hồ sơ bồi thường nộp trùng của Bảo Việt

### 1. Bối cảnh & Vấn đề

![Thẩm định viên Bảo Việt rà hồ sơ bồi thường nộp trùng](minh_hoa.png)

*Thẩm định viên Bảo Việt rà hồ sơ bồi thường nộp trùng*

Mỗi tháng, **Bảo Việt** nhận hàng trăm nghìn hồ sơ bồi thường bảo hiểm sức khỏe. Một số hồ sơ bị **nộp trùng** (cùng CCCD, cùng ngày khám, cùng số tiền), do khách nộp lại khi chưa thấy phản hồi hoặc do cố ý. Bộ phận thẩm định cần danh sách mỗi hồ sơ trùng kèm **hồ sơ gốc** (hồ sơ đầu tiên có cùng bộ ba thông tin).

Hàm `duplicates_slow` (có sẵn) so từng cặp hồ sơ: đúng và đã được duyệt, nhưng với 300.000 hồ sơ nó cần hàng chục tỉ phép so sánh. Nhiệm vụ: viết `duplicates_fast` cho **đúng y hệt** kết quả của bản cũ, mỗi hồ sơ chỉ tra một lần (Session 13: tuple làm khóa của dict).

Bạn xây dựng module **"Bao Viet Duplicate Claim CLI"**.

### 2. Yêu cầu nghiệp vụ

`make_claims()`, `duplicates_slow`, `workload` có sẵn. Hồ sơ là bộ `(mã, CCCD, ngày khám, số tiền)`.

**Chức năng 1 — Xem số hồ sơ.**

**Chức năng 2 — Nhận hồ sơ mới** từ dòng `CCCD;ngày;số tiền`: CCCD 12 chữ số; ngày dạng `YYYY-MM-DD` (tháng 1–12, ngày 1–31); số tiền nguyên dương; mã hồ sơ `HS` và 4 chữ số, tăng dần.

**Chức năng 3 — Danh sách hồ sơ trùng** (`<mã> trùng <mã gốc>`, hoặc `Không có hồ sơ trùng.`).

**Chức năng 4 — Đo** bản cũ và bản mới với n = 1.000, 2.000, 4.000.

**Chức năng 5 — Thoát.**

Thông báo lỗi: `Hồ sơ phải có dạng CCCD;ngày;số tiền`, `CCCD phải gồm 12 chữ số`, `Ngày khám phải có dạng YYYY-MM-DD`, `Số tiền phải là số nguyên dương`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== BẢO VIỆT - HỒ SƠ BỒI THƯỜNG =====
1. Xem số hồ sơ
2. Nhận hồ sơ mới
3. Danh sách hồ sơ trùng
4. Đo bản cũ và bản mới
5. Thoát
Chọn chức năng (1-5): 1
Đang có 6 hồ sơ.

[menu chính]
Chọn chức năng (1-5): 3
HS0003 trùng HS0001
HS0005 trùng HS0002
HS0006 trùng HS0001

[menu chính]
Chọn chức năng (1-5): 2
CCCD;ngày;số tiền: 00120300456;2026-11-03;1250000
Lỗi: CCCD phải gồm 12 chữ số

[menu chính]
Chọn chức năng (1-5): 2
CCCD;ngày;số tiền: 001203004567;2026-11-31x;1250000
Lỗi: Ngày khám phải có dạng YYYY-MM-DD

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 4 in dạng sau (máy soạn đề, Python 3.13):

```plaintext
n | bản cũ (ms) | bản mới (ms)
1000 | 40.9 | 0.19
2000 | 159.8 | 0.37
4000 | 647.4 | 0.68
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Khớp bản cũ.** Cùng kết quả, cùng thứ tự trên dữ liệu mẫu và 300 bộ ngẫu nhiên.

**Bẫy 2 — Trùng nhiều lần.** Hồ sơ thứ ba cùng bộ ba vẫn trỏ về hồ sơ **gốc**, không trỏ về hồ sơ trùng trước nó.

**Bẫy 3 — Gần trùng.** Khác một trong ba thông tin (ví dụ ngày khám) thì không trùng.

**Bẫy 4 — Dữ liệu nhập sai.** Thiếu phần, CCCD 11 hoặc 13 số, ngày sai dạng, số tiền không dương; lỗi không làm tăng mã hồ sơ.

**Bẫy 5 — Tháng cao điểm.** 300.000 hồ sơ trong 2 giây; bản mới không so từng cặp.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Phân tích `duplicates_slow`: số phép so sánh trường hợp xấu nhất (không có hồ sơ trùng) theo n, Big-O; với 300.000 hồ sơ là bao nhiêu phép so sánh.
- Thiết kế `duplicates_fast` (dict sau mỗi hồ sơ mẫu), vì sao khóa là tuple; Big-O; bảng số đo chức năng 4 trên máy bạn.

**(3) Nghiên cứu mở rộng (mục cuối `PHAN_TICH.md`, được hỏi AI, phải ghi nguồn)**

- Tìm hiểu dict của CPython được cài thế nào: bảng địa chỉ mở (open addressing) và mảng chỉ mục gọn (compact dict, Python 3.6+), đổi kích thước khi đầy khoảng 2/3. So sánh với `HashTable` chaining của Session 13.
- Tạo `nghien_cuu.py`: thêm lần lượt 200 khóa vào một dict, in số khóa mỗi lần `sys.getsizeof` thay đổi; nhận xét các mốc đổi kích thước và hệ số tải lúc đó.

**(2) Triển khai code**

- Viết các hàm trong `ho_so_trung.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 5 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session14_TH10`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-14-thuc-hanh-cli/bai-10 rồi chép các tệp vào kho: `ho_so_trung.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu.
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
