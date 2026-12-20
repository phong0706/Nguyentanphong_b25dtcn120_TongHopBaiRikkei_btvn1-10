# Hệ thống báo cáo xếp hạng cửa hàng của Thế Giới Di Động

### 1. Bối cảnh & Vấn đề

![Quản lý vùng Thế Giới Di Động xem bảng xếp hạng cửa hàng](minh_hoa.png)

*Quản lý vùng Thế Giới Di Động xem bảng xếp hạng cửa hàng*

Quản lý vùng của **Thế Giới Di Động** xem bảng xếp hạng cửa hàng theo **nhiều tiêu chí** tự chọn, ví dụ "doanh thu giảm, hài lòng giảm": doanh thu là tiêu chí chính, cùng doanh thu thì điểm hài lòng cao trước; bằng nhau ở mọi tiêu chí thì mã cửa hàng nhỏ trước.

Bản cũ `SlowReport` (có sẵn, đúng) xếp **mỗi tiêu chí một lượt Bubble sort** trên cả bảng. Số cửa hàng gấp đôi thì thời gian mở báo cáo tăng khoảng bốn lần; với cả hệ thống, quản lý phải chờ rất lâu. Đội kỹ thuật yêu cầu viết lại **`Report`** cùng giao diện, **cùng kết quả và cùng thông báo lỗi**, dùng **một lần `sorted` với khóa tuple dựng từ các tiêu chí** (Session 17).

Bạn xây dựng module **"TGDD Store Ranking CLI"**.

### 2. Yêu cầu nghiệp vụ

`make_stores`, `make_fake_stores`, `parse_criteria`, `SlowReport` có sẵn. Mỗi cửa hàng là `[mã, tỉnh, doanh thu (triệu đồng), số đơn, điểm hài lòng]`. Tiêu chí hợp lệ: `doanh thu giảm`, `số đơn giảm`, `hài lòng giảm`, `tỉnh tăng` (tỉnh so như chuỗi, giống `sorted` mặc định).

**Chức năng 1 — Xếp hạng theo tiêu chí.**

**Chức năng 2 — Xem k cửa hàng dẫn đầu** (kiểm tra tiêu chí trước, k sau).

**Chức năng 3 — Cập nhật số liệu** (doanh thu, số đơn) của một cửa hàng.

**Chức năng 4 — Đo** bản cũ và bản mới với n = 250, 500, 1.000 cửa hàng.

**Chức năng 5 — Thoát.** Kết quả xếp hạng là **bản chép**: sửa kết quả không làm đổi dữ liệu.

Thông báo lỗi (in sau `Lỗi: `): `Tiêu chí không hợp lệ: <tc>`, `Tiêu chí bị lặp: <tc>`, `Cần ít nhất một tiêu chí`, `Số cửa hàng phải từ 1 đến <n>`, `Không có cửa hàng <mã>`, `Doanh thu phải là số nguyên từ 0 đến 100000 (triệu đồng)`, `Số đơn phải là số nguyên từ 0 đến 100000`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== THẾ GIỚI DI ĐỘNG - XẾP HẠNG CỬA HÀNG =====
1. Xếp hạng theo tiêu chí
2. Xem k cửa hàng dẫn đầu
3. Cập nhật số liệu cửa hàng
4. Đo bản cũ và bản mới
5. Thoát
Chọn chức năng (1-5): 1
Tiêu chí: doanh thu giảm, số đơn giảm, hài lòng giảm, tỉnh tăng
Nhập tiêu chí, cách nhau bằng dấu phẩy: doanh thu giảm, hài lòng giảm
1. TG02 | TP.HCM | 1250 triệu | 520 đơn | 4.4 điểm
2. TG04 | TP.HCM | 960 triệu | 520 đơn | 4.6 điểm
3. TG06 | Hà Nội | 960 triệu | 450 đơn | 4.5 điểm
4. TG03 | Đà Nẵng | 820 triệu | 390 đơn | 4.8 điểm
5. TG01 | Hà Nội | 820 triệu | 410 đơn | 4.6 điểm
6. TG05 | Cần Thơ | 540 triệu | 300 đơn | 4.8 điểm

[menu chính]
Chọn chức năng (1-5): 1
Tiêu chí: doanh thu giảm, số đơn giảm, hài lòng giảm, tỉnh tăng
Nhập tiêu chí, cách nhau bằng dấu phẩy: doanh số giảm
Lỗi: Tiêu chí không hợp lệ: doanh số giảm

[menu chính]
Chọn chức năng (1-5): 2
Nhập tiêu chí, cách nhau bằng dấu phẩy: hài lòng giảm
Số cửa hàng: 2
1. TG03 | Đà Nẵng | 820 triệu | 390 đơn | 4.8 điểm
2. TG05 | Cần Thơ | 540 triệu | 300 đơn | 4.8 điểm

[menu chính]
Chọn chức năng (1-5): 2
Nhập tiêu chí, cách nhau bằng dấu phẩy: số đơn giảm
Số cửa hàng: 9
Lỗi: Số cửa hàng phải từ 1 đến 6

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 4 in dạng sau (máy soạn đề, Python 3.13.18):

```plaintext
n | bản cũ (ms) | bản mới (ms)
250 | 6.9 | 0.2
500 | 27.2 | 0.4
1000 | 110.3 | 1.2
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Trộn chiều tăng và giảm.** "tỉnh tăng, doanh thu giảm": không dùng được `reverse=True`; chỉ đổi dấu trường số.

**Bẫy 2 — Cùng kết quả và lỗi.** 120 bảng ngẫu nhiên có nhiều cửa hàng bằng nhau, tiêu chí ngẫu nhiên (cả sai và rỗng), k và số liệu sai: đúng như `SlowReport`.

**Bẫy 3 — Bản chép.** Sửa một dòng của kết quả không làm đổi dữ liệu cửa hàng.

**Bẫy 4 — Dữ liệu lớn.** `Report` xếp 50.000 cửa hàng theo 3 tiêu chí trong 3 giây; không gọi `SlowReport`, không `list.sort()`.

**Bẫy 5 — Thứ tự kiểm tra lỗi.** Tiêu chí sai báo trước k sai; mã không có báo trước số liệu sai.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Đọc `SlowReport.rank`: số phép so sánh với c tiêu chí và n cửa hàng; vì sao bản cũ vẫn đúng thứ tự (gợi ý: Bubble sort ổn định, xếp từ tiêu chí phụ tới tiêu chí chính).
- Thiết kế `Report.rank`: khóa tuple dựng từ tiêu chí, vì sao thêm mã ở cuối khóa cho cùng kết quả với bản cũ; Big-O; vì sao kết quả phải là bản chép.
- Bảng số đo chức năng 4 trên máy bạn (ghi phiên bản Python): n gấp đôi thì mỗi bản tăng mấy lần?
- **Nghiên cứu mở rộng (AI-1):** tìm hiểu cách `sorted` dùng tham số `key` (mỗi phần tử chỉ tính khóa một lần, còn gọi là *decorate – sort – undecorate*) và `functools.cmp_to_key`; tạo thêm tệp `nghien_cuu.py` (nộp cùng bài) đếm số lần gọi hàm khóa so với số lần gọi hàm so sánh khi xếp 10.000 cửa hàng, và đo thời gian hai cách; ghi nguồn đã đọc.

**(2) Triển khai code**

- Viết các hàm trong `xep_hang_cua_hang.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session18_TH10`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-18-thuc-hanh-cli/bai-10 rồi chép các tệp vào kho: `xep_hang_cua_hang.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 cho phần sửa và viết mã; AI-1 cho phần nghiên cứu mở rộng (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
