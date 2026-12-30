# Tối ưu gợi ý combo quà tặng của chuỗi mẹ và bé Con Cưng

### 1. Bối cảnh & Vấn đề

![Khách mua quà ở Con Cưng nhờ nhân viên gợi ý combo hai món vừa đúng ngân sách](minh_hoa.png)

*Khách mua quà ở Con Cưng nhờ nhân viên gợi ý combo hai món vừa đúng ngân sách*

Quầy quà tặng của **Con Cưng** gợi ý **combo hai món quà có tổng giá đúng bằng ngân sách** của khách. Nhân viên đã quen với bản cũ: trong các cặp hợp lệ, bản cũ chọn cặp có **món thứ nhất đứng sớm nhất trên kệ**, rồi món thứ hai sớm nhất.

Bản cũ (`slow_combo`, `slow_many`, **có sẵn**) thử mọi cặp nên **đúng nhưng chậm**: với 100.000 món, ngân sách không có combo phải thử gần 5 tỉ cặp. Bạn viết **bản mới trả đúng cặp mà bản cũ trả**, dùng **bảng băm** (Session 21) làm **chỉ mục** dựng một lần, rồi **đo** hai bản. Cách "duyệt một lượt" của Lesson 03 tìm được một cặp hợp lệ nhưng **không chắc là cặp của bản cũ**.

Bạn xây dựng **"Con Cưng Gift Combo CLI"**.

### 2. Yêu cầu nghiệp vụ

`make_items()` cho 9 bộ `(mã, tên, giá nghìn đồng)` theo thứ tự trưng bày, chưa xếp theo giá; vị trí tính từ 0.

- **Chức năng 1 — Xem món quà**, cuối cùng `Có <n> món`.

- **Chức năng 2 — Gợi ý combo** bằng bản mới: in `Ngân sách <b>: <mã> <tên> (<giá>) + <mã> <tên> (<giá>)` hoặc `Ngân sách <b>: không có combo`.

- **Chức năng 3 — Thêm món quà** (tên 1 đến 30 ký tự, giá; mã tự sinh `CC` và số thứ tự): in `Đã thêm <mã> | <tên> | <giá>`; chỉ mục được cập nhật ngay.

- **Chức năng 4 — Đo bản cũ và bản mới** với n = 500, 1.000, 2.000 món.

- **Chức năng 5 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `): `Ngân sách phải là số nguyên từ 1 đến 100000` (dùng cho cả giá), `Tên món quà phải có từ 1 đến 30 ký tự`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== CON CƯNG - COMBO QUÀ VỪA ĐÚNG NGÂN SÁCH =====
1. Xem món quà
2. Gợi ý combo
3. Thêm món quà
4. Đo bản cũ và bản mới
5. Thoát
Chọn chức năng (1-5): 1
CC01 | Bình sữa | 180
CC02 | Yếm ăn | 60
CC03 | Gấu bông | 240
CC04 | Khăn sữa | 60
CC05 | Xe đẩy mini | 420
CC06 | Bộ xếp hình | 180
CC07 | Tất sơ sinh | 45
CC08 | Sách vải | 120
CC09 | Lục lạc | 60
Có 9 món

[menu chính]
Chọn chức năng (1-5): 2
Ngân sách (nghìn đồng): 300
Ngân sách 300: CC01 Bình sữa (180) + CC08 Sách vải (120)

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 4 in dạng sau (máy soạn đề, Python 3.13.18):

```plaintext
n | bản cũ (ms) | bản mới (ms)
n=500 | 69.2 | 0.41
n=1000 | 266.9 | 0.75
n=2000 | 1008.1 | 1.58
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Đúng cặp của bản cũ.** Ngân sách 300: kết quả là `CC01 + CC08` (180 + 120), không phải `CC02 + CC03` (60 + 240) mà cách duyệt một lượt gặp trước.

**Bẫy 2 — Nhiều món cùng giá.** Ba món giá 60: ngân sách 120 cho `CC02 + CC04`.

**Bẫy 3 — Không ghép một món với chính nó.** Ngân sách 840 không có combo cho đến khi thêm món thứ hai giá 420.

**Bẫy 4 — Chỉ mục khớp dữ liệu.** `fast_many` dựng chỉ mục **một lần**; `add_item` cập nhật tại chỗ.

**Bẫy 5 — Danh mục lớn.** 100.000 món, loạt ngân sách trong 3 giây.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Số cặp bản cũ phải thử trong trường hợp xấu nhất; vì sao cách duyệt một lượt của Lesson 03 có thể trả cặp khác bản cũ (chạy tay ngân sách 300).
- Thiết kế bản mới: chỉ mục lưu gì; cách tìm vị trí `j` nhỏ nhất đứng **sau** `i` có giá cần tìm; Big-O; bảng số đo chức năng 4 trên máy bạn (ghi phiên bản Python).
- **Nghiên cứu mở rộng (AI-1):** tra từ điển trung bình O(1) nhưng xấu nhất O(n). Tìm hiểu "va chạm băm"; tạo thêm `nghien_cuu.py` (nộp cùng bài) có một lớp khóa mà `__hash__` luôn trả cùng một số, đo thời gian đưa 500, 1.000, 2.000 khóa vào từ điển so với lớp khóa băm theo giá trị; nêu vì sao khóa số nguyên, chuỗi không gặp trường hợp này; ghi nguồn.

**(2) Triển khai code**

- Viết các hàm trong `combo_qua.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session22_TH10`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-22-thuc-hanh-cli/bai-10 rồi chép các tệp vào kho: `combo_qua.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 cho phần viết mã; AI-1 cho phần nghiên cứu mở rộng (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
