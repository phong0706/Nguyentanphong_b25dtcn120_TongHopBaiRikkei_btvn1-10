# Tối ưu báo cáo sản lượng theo ngày của nhà máy Vinamilk

### 1. Bối cảnh & Vấn đề

![Trưởng ca nhà máy Vinamilk chờ báo cáo sản lượng tải xong](minh_hoa.png)

*Trưởng ca nhà máy Vinamilk chờ báo cáo sản lượng tải xong*

Phòng điều hành nhà máy **Vinamilk** báo cáo **sản lượng theo ngày** (nghìn hộp) của từng dây chuyền. Mỗi sáng, trưởng ca dán vào một **loạt yêu cầu**: tổng sản lượng từ ngày `a` đến ngày `b`, hoặc `k` ngày liên tiếp có sản lượng cao nhất.

Bản cũ (`slow_total`, `slow_best`, `slow_report`, **có sẵn**) cho kết quả **đúng** nhưng cộng lại từng ngày cho mỗi yêu cầu; với 300.000 ngày và 100.000 yêu cầu thì chạy hàng giờ. Bạn viết **bản mới cho cùng kết quả** bằng **mảng cộng dồn** (Session 21), giữ bản cũ để đối chiếu, rồi **đo** hai bản.

Bạn xây dựng **"Vinamilk Output Report CLI"**.

### 2. Yêu cầu nghiệp vụ

`make_output()` cho sản lượng 12 ngày, **ngày tính từ 1**, khoảng ngày gồm cả hai đầu. Yêu cầu viết `T a b` (tổng từ ngày a đến b) hoặc `K k` (kỳ k ngày cao nhất), không phân biệt hoa thường, cách nhau bởi `;`.

- **Chức năng 1 — Xem sản lượng từng ngày**, cuối cùng `Có <n> ngày`.

- **Chức năng 2 — Chạy loạt yêu cầu** bằng bản mới: mỗi yêu cầu một dòng `Ngày <a> đến <b>: <t> nghìn hộp` hoặc `Kỳ <k> ngày cao nhất: ngày <s> đến <e>, <t> nghìn hộp`; cuối cùng `Đã chạy <m> yêu cầu`.

- **Chức năng 3 — Đo bản cũ và bản mới** với n = 2.000, 4.000, 8.000 ngày (`benchmark` có sẵn).

- **Chức năng 4 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `): `Chưa nhập yêu cầu nào`, `Yêu cầu thứ <m> không hợp lệ: <chuỗi đã nhập>`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== VINAMILK - BÁO CÁO SẢN LƯỢNG THEO NGÀY =====
1. Xem sản lượng từng ngày
2. Chạy loạt yêu cầu
3. Đo bản cũ và bản mới
4. Thoát
Chọn chức năng (1-4): 1
Ngày 1: 320 nghìn hộp
Ngày 2: 340 nghìn hộp
Ngày 3: 310 nghìn hộp
Ngày 4: 0 nghìn hộp
Ngày 5: 280 nghìn hộp
Ngày 6: 360 nghìn hộp
Ngày 7: 390 nghìn hộp
Ngày 8: 370 nghìn hộp
Ngày 9: 150 nghìn hộp
Ngày 10: 330 nghìn hộp
Ngày 11: 390 nghìn hộp
Ngày 12: 340 nghìn hộp
Có 12 ngày

[menu chính]
Chọn chức năng (1-4): 2
Các yêu cầu (T a b hoặc K k, cách nhau bởi ;): T 6 8; K 3; t 4 4
Ngày 6 đến 8: 1120 nghìn hộp
Kỳ 3 ngày cao nhất: ngày 6 đến 8, 1120 nghìn hộp
Ngày 4 đến 4: 0 nghìn hộp
Đã chạy 3 yêu cầu

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 3 in dạng sau (máy soạn đề, Python 3.13.18):

```plaintext
n | bản cũ (ms) | bản mới (ms)
n=2000 | 98.9 | 0.38
n=4000 | 366.7 | 0.71
n=8000 | 1434.8 | 1.30
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Cùng kết quả với bản cũ.** Kể cả quy tắc "bằng nhau chọn kỳ sớm nhất" và ngày sản lượng 0.

**Bẫy 2 — Khoảng một ngày, kỳ bằng cả dữ liệu.** `T 4 4` cho 0; `K 12` cho đúng một kỳ.

**Bẫy 3 — Yêu cầu sai.** `T 9 2`, ngày ngoài dữ liệu, thiếu hoặc thừa số, chữ lạ: báo đúng số thứ tự, **không chạy yêu cầu nào**.

**Bẫy 4 — Dựng một lần.** `fast_report` chỉ gọi `build_prefix` **một lần** cho cả loạt; `fast_total` không có vòng lặp.

**Bẫy 5 — Dữ liệu lớn.** 300.000 ngày, 100.000 yêu cầu trong 3 giây.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Số phép cộng của từng hàm bản cũ; thiết kế bản mới (công thức hai ô cho `T` và cho kỳ bắt đầu ở ngày `s`), Big-O mới; vì sao dựng mảng cộng dồn ngoài vòng lặp yêu cầu.
- Lý do bản mới cho cùng kết quả; bảng số đo chức năng 3 trên máy bạn (ghi phiên bản Python); tỉ lệ thời gian khi n gấp đôi.
- **Nghiên cứu mở rộng (AI-1):** tìm hiểu `itertools.accumulate` và tham số `initial`; tạo thêm `nghien_cuu.py` (nộp cùng bài) viết `build_prefix_accumulate` cho cùng kết quả với `build_prefix`, đo hai cách ở n = 10.000, 100.000, 1.000.000; nêu khi nào dùng hàm thư viện, khi nào tự viết; ghi nguồn.

**(2) Triển khai code**

- Viết các hàm trong `san_luong.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session22_TH09`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-22-thuc-hanh-cli/bai-09 rồi chép các tệp vào kho: `san_luong.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 cho phần viết mã; AI-1 cho phần nghiên cứu mở rộng (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
