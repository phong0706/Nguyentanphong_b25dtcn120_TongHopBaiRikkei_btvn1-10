# Tối ưu kho phô mai tự làm của Pizza 4P's

### 1. Bối cảnh & Vấn đề

![Bếp trưởng Pizza 4P's xuất phô mai theo hạn dùng](minh_hoa.png)

*Bếp trưởng Pizza 4P's xuất phô mai theo hạn dùng*

**Pizza 4P's** tự làm phô mai tươi; mỗi mẻ là một **lô** có hạn dùng ngắn. Bếp xuất **hạn dùng sớm nhất trước** và bỏ lô hết hạn trước khi xuất. Bản cũ `SlowPantry` (có sẵn) **đúng** nhưng mọi thao tác **duyệt cả kho**. Kho trung tâm có hàng chục nghìn lô nên phần mềm chậm vào giờ chuẩn bị.

Bạn viết lại thành `Pantry` dùng **tìm kiếm nhị phân** (Session 19), từ điển và một **biến tổng**, cho **cùng kết quả và cùng thông báo lỗi** với bản cũ, kể cả tác dụng phụ (báo thiếu hàng nhưng lô hết hạn vẫn đã bị bỏ).

Bạn xây dựng **"Pizza 4P's Cheese Pantry CLI"**.

### 2. Yêu cầu nghiệp vụ

Một lô là `(hạn dùng, mã lô, số phần)`. Kho xếp theo hạn dùng, cùng hạn theo mã. Đúng ngày hạn dùng vẫn dùng được. `check_lot`, `check_date`, `check_qty` có sẵn; bản mới tự chọn cách lưu.

- **Chức năng 1 — Xem kho**: `<hạn> | <mã> | <k> phần` và `Tổng <n> phần`.

- **Chức năng 2 — Nhập lô** (mã, hạn dùng, số phần): in `Đã nhập <mã>`.

- **Chức năng 3 — Xuất phô mai** (hôm nay, số phần): bỏ lô hết hạn, lấy từ lô hạn sớm nhất, in `<mã>: <k> phần` và `Đã xuất <n> phần từ <m> lô`; lô hết thì bỏ.

- **Chức năng 4 — Bỏ lô hết hạn** (hôm nay): `Đã bỏ <k> lô hết hạn`.

- **Chức năng 5 — Đếm lô hết hạn đến một ngày** (gồm ngày đó): `Có <k> lô hết hạn đến <ngày>`.

- **Chức năng 6 — Đo bản cũ và bản mới**: n = 2.000, 4.000, 8.000 lô, 300 lượt.

- **Chức năng 7 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `, giữ đúng như bản cũ): `Mã lô phải có dạng LO và 6 chữ số`, `Mã lô đã có: <mã>`, `Ngày phải có dạng YYYY-MM-DD`, `Số phần phải là số nguyên từ 1 đến 1000`, `Chỉ còn <k> phần dùng được`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== PIZZA 4P'S - KHO PHÔ MAI TỰ LÀM =====
1. Xem kho
2. Nhập lô
3. Xuất phô mai
4. Bỏ lô hết hạn
5. Đếm lô hết hạn đến một ngày
6. Đo bản cũ và bản mới
7. Thoát
Chọn chức năng (1-7): 1
2027-01-03 | LO100002 | 8 phần
2027-01-05 | LO100001 | 20 phần
2027-01-05 | LO100004 | 6 phần
2027-01-08 | LO100003 | 15 phần
2027-01-12 | LO100005 | 30 phần
Tổng 79 phần

[menu chính]
Chọn chức năng (1-7): 3
Hôm nay: 2027-01-04
Số phần cần: 12
LO100001: 12 phần
Đã xuất 12 phần từ 1 lô

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 6 in dạng sau (máy soạn đề, Python 3.13.18):

```plaintext
n | bản cũ (ms) | bản mới (ms)
2000 | 100.3 | 1.9
4000 | 219.6 | 2.9
8000 | 839.7 | 5.2
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Hết hạn hôm qua.** Xuất ngày 2027-01-04: `LO100002` (hạn 01-03) bị bỏ, không được xuất.

**Bẫy 2 — Đúng ngày hạn, lấy qua nhiều lô.** Ngày 2027-01-05 xuất 30 phần: hết ba lô rồi 1 phần của `LO100005`.

**Bẫy 3 — Thiếu hàng.** Báo lỗi, không xuất gì; lô hết hạn vẫn đã bị bỏ như bản cũ.

**Bẫy 4 — Cùng kết quả với bản cũ.** Trên 80 chuỗi thao tác ngẫu nhiên có dữ liệu sai.

**Bẫy 5 — Kho trung tâm.** 200.000 lô, 20.000 lượt trong 3 giây; `add`, `count_until`, `total` không duyệt kho.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Số bước từng thao tác của `SlowPantry`; thiết kế `Pantry` (cấu trúc lưu, biến tổng, giải thuật từng thao tác) và Big-O mới; vì sao lô hết hạn và lô được xuất luôn nằm liền nhau ở đầu kho.
- Lý do bản mới cho cùng kết quả và cùng lỗi (thứ tự kiểm tra, tác dụng phụ của `take`); bảng số đo chức năng 6 trên máy bạn, ghi phiên bản Python.
- **Nghiên cứu mở rộng (AI-1):** tìm hiểu **hàng đợi ưu tiên** (`heapq`) và vì sao nó hợp với "lấy phần tử nhỏ nhất"; tạo thêm `nghien_cuu.py` (nộp cùng bài) đo 50.000 lần nhập + 50.000 lần lấy lô hạn sớm nhất bằng `heapq` so với list giữ xếp bằng `insort`; nêu thao tác nào `heapq` không làm nhanh được (gợi ý: đếm lô đến một ngày); ghi nguồn.

**(2) Triển khai code**

- Viết các hàm trong `kho_pho_mai.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 5 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session20_TH10`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-20-thuc-hanh-cli/bai-10 rồi chép các tệp vào kho: `kho_pho_mai.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 cho phần viết mã; AI-1 cho phần nghiên cứu mở rộng (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
