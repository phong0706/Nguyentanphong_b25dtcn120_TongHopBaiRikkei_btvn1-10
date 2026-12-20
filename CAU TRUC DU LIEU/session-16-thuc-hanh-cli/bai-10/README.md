# Hệ thống báo cáo mẫu máy bán chạy của FPT Shop

### 1. Bối cảnh & Vấn đề

![Quản lý FPT Shop xem báo cáo mẫu máy bán chạy cuối ngày](minh_hoa.png)

*Quản lý FPT Shop xem báo cáo mẫu máy bán chạy cuối ngày*

Cuối mỗi ngày, quản lý vùng của **FPT Shop** xem báo cáo **mẫu máy bán chạy**: tổng số máy bán của từng mẫu, nhiều trước; cùng số thì mã mẫu theo thứ tự chữ. Dữ liệu là các dòng bán `(mã mẫu máy, số lượng)` lấy từ hóa đơn của hàng trăm cửa hàng, có dòng hỏng (mã trống, số lượng sai). Hàm `slow_report` (có sẵn) cho kết quả đúng, nhưng với vài chục nghìn dòng thì chạy hàng phút.

Bạn phải viết `sales_report` **cho đúng cùng kết quả** với `slow_report` trên **mọi** đầu vào (kể cả thứ tự các dòng bỏ qua), nhưng nhanh hơn nhiều, rồi đo để chứng minh.

Bạn xây dựng module **"FPT Shop Best Sellers CLI"**.

### 2. Yêu cầu nghiệp vụ

`make_sales`, `slow_report`, `add_sale` có sẵn; đọc kỹ `slow_report` để biết chính xác quy tắc (chuẩn hóa mã, số lượng hợp lệ, thứ tự dòng).

**Chức năng 1 — Xem báo cáo** (`1. IP15-128: 3 máy`, rồi các dòng `Bỏ qua dòng <k>: ...`; không có dòng nào thì `Chưa có dòng bán`).

**Chức năng 2 — Thêm dòng bán** (`Đã thêm dòng <k>`; báo cáo sẽ tự bỏ qua dòng sai).

**Chức năng 3 — Đo** bản cũ và bản mới với n = 500, 1.000, 2.000 dòng của 50 mẫu máy.

**Chức năng 4 — Thoát.**

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== FPT SHOP - MẪU MÁY BÁN CHẠY =====
1. Xem báo cáo bán chạy
2. Thêm dòng bán
3. Đo bản cũ và bản mới
4. Thoát
Chọn chức năng (1-4): 1
1. IP15-128: 3 máy
2. OPPO-A3: 3 máy
3. SS-A55: 3 máy
4. RN13: 1 máy
Bỏ qua dòng 4: số lượng 'x' không hợp lệ
Bỏ qua dòng 6: mã máy trống
Bỏ qua dòng 8: số lượng '0' không hợp lệ

[menu chính]
Chọn chức năng (1-4): 2
Mã mẫu máy: rn13
Số lượng: 5
Đã thêm dòng 10

[menu chính]
Chọn chức năng (1-4): 2
Mã mẫu máy: SS-A55
Số lượng: 2.5
Đã thêm dòng 11

[menu chính]
Chọn chức năng (1-4): 1
1. RN13: 6 máy
2. IP15-128: 3 máy
3. OPPO-A3: 3 máy
4. SS-A55: 3 máy
Bỏ qua dòng 4: số lượng 'x' không hợp lệ
Bỏ qua dòng 6: mã máy trống
Bỏ qua dòng 8: số lượng '0' không hợp lệ
Bỏ qua dòng 11: số lượng '2.5' không hợp lệ

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 3 in dạng sau (máy soạn đề, Python 3.13.18):

```plaintext
n | bản cũ (ms) | bản mới (ms)
500 | 1.7 | 0.2
1000 | 3.1 | 0.3
2000 | 6.0 | 0.5
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Mã viết khác kiểu.** `ip15-128` và `IP15-128` là một mẫu; `" b2 "` là `B2`.

**Bẫy 2 — Dòng hỏng.** Mã trống; số lượng `0`, `-1`, `x`, `2.5`: bỏ qua với đúng thông báo, đúng số dòng (đếm từ 1), theo thứ tự.

**Bẫy 3 — Cùng số máy.** Ba mẫu cùng 3 máy: theo mã.

**Bẫy 4 — Cùng kết quả với bản cũ** trên 300 bộ ngẫu nhiên; không sửa danh sách dòng bán.

**Bẫy 5 — Dữ liệu lớn.** 200.000 dòng của 200 mẫu máy trong 2 giây; không gọi lại `slow_report`, không dùng `count()`, `sort()`, `sorted()`.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Đọc `slow_report`: Big-O theo số dòng n, tổng số máy U và số mẫu máy m; phần nào chậm nhất? Bộ nhớ phụ của list `units` là bao nhiêu?
- Thiết kế `sales_report`: lưu gì, Big-O; vì sao chọn thuật toán sắp xếp đó cho m mẫu máy; vì sao kết quả chắc chắn giống bản cũ.
- Bảng số đo chức năng 3 trên máy bạn (ghi phiên bản Python).
- **Nghiên cứu mở rộng (AI-1):** tìm hiểu `collections.Counter` và `most_common`; nó có cho đúng thứ tự "cùng số thì theo mã" không? Tạo thêm tệp `nghien_cuu.py` (nộp cùng bài) viết báo cáo bằng `Counter`, kiểm tra cùng kết quả và đo thời gian; ghi nguồn đã đọc.

**(2) Triển khai code**

- Viết các hàm trong `ban_chay.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session16_TH10`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-16-thuc-hanh-cli/bai-10 rồi chép các tệp vào kho: `ban_chay.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 cho phần viết mã; AI-1 cho phần nghiên cứu mở rộng (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
