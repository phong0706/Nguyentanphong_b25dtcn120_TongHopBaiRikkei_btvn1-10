# Tối ưu bảng xếp hạng tài xế của Lalamove

### 1. Bối cảnh & Vấn đề

![Điều phối viên Lalamove chờ bảng xếp hạng tài xế cuối tuần tải xong](minh_hoa.png)

*Điều phối viên Lalamove chờ bảng xếp hạng tài xế cuối tuần tải xong*

Cuối mỗi tuần, **Lalamove** xếp hạng tài xế theo **số chuyến** để tính thưởng. Hạng của một tài xế bằng 1 cộng số tài xế có số chuyến **lớn hơn**: ba người cùng 73 chuyến đều hạng 2 và người kế tiếp hạng 5.

Bản cũ `slow_ranks` (**có sẵn**) cho kết quả **đúng** nhưng so mỗi tài xế với mọi tài xế khác; với 200.000 tài xế, bảng thưởng trễ nhiều giờ. Bạn viết **bản mới cho cùng kết quả**, kèm hai bằng chứng: **đối chiếu** với bản cũ trên hàng trăm bộ sinh theo hạt giống, và **số đo** ở các kích thước gấp đôi dần.

Bạn xây dựng **"Lalamove Driver Ranking CLI"**.

### 2. Yêu cầu nghiệp vụ

`fast_ranks(counts)` trả list hạng **theo đúng thứ tự đầu vào**, không sửa `counts`, không dùng hai vòng lặp lồng nhau.

- **Chức năng 1 — Xem bảng xếp hạng** (dùng bản mới): mỗi dòng `Hạng <h> | <mã> | <c> chuyến`, xếp theo hạng, cùng hạng theo mã; cuối cùng `Có <n> tài xế`.

- **Chức năng 2 — Thêm tài xế**: mã `LA` và 3 chữ số (nhận chữ thường), số chuyến 0 đến 2000. In `Đã thêm <mã>: <c> chuyến`.

- **Chức năng 3 — Đối chiếu bản cũ và bản mới**: nhập hạt giống (0 đến 9999) và số bộ (1 đến 5000); mỗi bộ có 0 đến 8 tài xế, số chuyến 0 đến 4. In `Hạt giống <s>: bản mới khớp bản cũ ở cả <r> bộ` hoặc `Hạt giống <s>: lệch <k>/<r> bộ, bộ lệch đầu tiên <list>`.

- **Chức năng 4 — Đo bản cũ và bản mới** với n = 500, 1.000, 2.000 tài xế (`benchmark` có sẵn). **Chức năng 5 — Thoát**: in `Tạm biệt!`.

Thông báo lỗi (in sau `Lỗi: `): `Mã tài xế phải có dạng LA và 3 chữ số`, `Mã tài xế đã có: <mã>`, `Số chuyến phải là số nguyên từ 0 đến 2000`, `Hạt giống phải là số nguyên từ 0 đến 9999`, `Số bộ phải là số nguyên từ 1 đến 5000`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== LALAMOVE - XẾP HẠNG TÀI XẾ THEO SỐ CHUYẾN =====
1. Xem bảng xếp hạng
2. Thêm tài xế
3. Đối chiếu bản cũ và bản mới
4. Đo bản cũ và bản mới
5. Thoát
Chọn chức năng (1-5): 1
Hạng 1 | LA102 | 91 chuyến
Hạng 2 | LA101 | 73 chuyến
Hạng 2 | LA103 | 73 chuyến
Hạng 2 | LA106 | 73 chuyến
Hạng 5 | LA104 | 58 chuyến
Hạng 5 | LA107 | 58 chuyến
Hạng 7 | LA108 | 12 chuyến
Hạng 8 | LA105 | 0 chuyến
Có 8 tài xế

[menu chính]
Chọn chức năng (1-5): 3
Hạt giống: 7
Số bộ: 300
Hạt giống 7: bản mới khớp bản cũ ở cả 300 bộ

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 4 in dạng sau (máy soạn đề, Python 3.13.18):

```plaintext
n | bản cũ (ms) | bản mới (ms)
n=500 | 6.6 | 0.09
n=1000 | 27.4 | 0.21
n=2000 | 114.4 | 0.43
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Đồng hạng.** Hạng nhảy cóc sau nhóm đồng hạng (1, 2, 2, 2, 5), không phải 1, 2, 2, 2, 3.

**Bẫy 2 — Giữ thứ tự đầu vào.** Hạng trả về theo thứ tự đăng ký; `counts` không đổi.

**Bẫy 3 — Rỗng, một tài xế, tất cả bằng nhau.** `[]`; `[1]`; mọi người hạng 1.

**Bẫy 4 — Đối chiếu tái lập.** Cùng hạt giống cùng kết quả; mỗi hàm nhận bản sao của bộ.

**Bẫy 5 — Dữ liệu lớn.** 200.000 tài xế trong 2 giây; `fast_ranks` không gọi `count`, `index`.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Số phép so sánh của bản cũ với n tài xế; thiết kế bản mới và Big-O.
- Bằng chứng cùng kết quả: kết quả chức năng 3 với ba hạt giống.
- Bảng số đo chức năng 4 trên máy bạn (ghi phiên bản Python); tỉ lệ khi n gấp đôi của từng bản.
- **Nghiên cứu mở rộng (AI-1):** tìm hiểu `cProfile` và `pstats`; tạo thêm `nghien_cuu.py` (nộp cùng bài) chạy hai bản với 3.000 tài xế dưới `cProfile`, in số lời gọi hàm và hàm tốn thời gian nhất; nêu `cProfile` trả lời câu hỏi nào mà `timeit` không trả lời được; ghi nguồn.

**(2) Triển khai code**

- Viết các hàm trong `xep_hang_tai_xe.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session24_TH09`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-24-thuc-hanh-cli/bai-09 rồi chép các tệp vào kho: `xep_hang_tai_xe.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 cho phần viết mã; AI-1 cho phần nghiên cứu mở rộng (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
