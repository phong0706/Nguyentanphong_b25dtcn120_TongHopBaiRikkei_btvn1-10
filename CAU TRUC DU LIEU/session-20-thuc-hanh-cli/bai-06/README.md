# Hệ thống tra cứu số hiệu bưu gửi EMS của Bưu điện Việt Nam

### 1. Bối cảnh & Vấn đề

![Nhân viên VNPost kiểm tra số hiệu bưu gửi trong kho](minh_hoa.png)

*Nhân viên VNPost kiểm tra số hiệu bưu gửi trong kho*

Mỗi bưu cục của **Bưu điện Việt Nam (VNPost)** giữ danh sách số hiệu bưu gửi EMS đang lưu kho, dạng `EE` + 9 chữ số + `VN`. Nhân viên quét số hiệu khi nhận hàng, khi phát xong, và kiểm tra hàng loạt cuối ca.

Hai nhóm kỹ thuật tranh luận: nhóm A giữ **list luôn xếp** và tra bằng **tìm kiếm nhị phân** (Session 19); nhóm B dùng **set** (Session 13). Thay vì tranh luận, trưởng nhóm yêu cầu cài cả hai trong một lớp `Tracker`, giữ hai cấu trúc **luôn khớp**, và **đo** thời gian tra lẫn bộ nhớ bằng `timeit`, `sys.getsizeof` để chọn bằng số liệu.

Bạn xây dựng module **"VNPost EMS Tracker CLI"**.

### 2. Yêu cầu nghiệp vụ

`Tracker` giữ `codes` (list luôn xếp tăng dần) và `code_set` (set cùng nội dung). Số hiệu không phân biệt hoa thường. Kiểm tra hàng loạt dùng `has_list`.

- **Chức năng 1 — Xem bưu gửi trong kho**: mỗi dòng `<vị trí>. <số hiệu>`, từ 0.

- **Chức năng 2 — Nhận bưu gửi**: in `Đã nhận <số hiệu> ở vị trí <i>`.

- **Chức năng 3 — Phát xong bưu gửi**: bỏ khỏi cả list và set, in `Đã phát <số hiệu>`.

- **Chức năng 4 — Kiểm tra hàng loạt**: nhập nhiều số hiệu cách nhau bởi khoảng trắng hoặc dấu phẩy; in `Có <k>/<n> số hiệu trong kho` và, nếu thiếu, `Không có: <các số hiệu>`.

- **Chức năng 5 — Đo so sánh**: n = 100.000, 200.000, 400.000 số hiệu, 20.000 lần tra; in thời gian hai cách và kích thước list, set (KB).

- **Chức năng 6 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `): `Số hiệu phải có dạng EE, 9 chữ số, VN`, `Số hiệu đã có: <số hiệu>`, `Không có số hiệu: <số hiệu>`, `Chưa nhập số hiệu nào`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== VNPOST - TRA BƯU GỬI EMS =====
1. Xem bưu gửi trong kho
2. Nhận bưu gửi
3. Phát xong bưu gửi
4. Kiểm tra hàng loạt
5. Đo so sánh list và set
6. Thoát
Chọn chức năng (1-6): 1
0. EE100200301VN
1. EE100200315VN
2. EE100200342VN
3. EE100200388VN
4. EE100200410VN
5. EE100200457VN
6. EE100200493VN
7. EE100200520VN

[menu chính]
Chọn chức năng (1-6): 2
Số hiệu: ee100200400vn
Đã nhận EE100200400VN ở vị trí 4

[menu chính]
Chọn chức năng (1-6): 2
Số hiệu: EE100200315VN
Lỗi: Số hiệu đã có: EE100200315VN

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 5 in dạng sau (máy soạn đề, Python 3.13.18):

```plaintext
n | list nhị phân (ms) | set (ms) | list (KB) | set (KB)
100000 | 13.3 | 3.3 | 782 | 4096
200000 | 18.8 | 3.9 | 1585 | 8192
400000 | 28.8 | 5.5 | 3215 | 16384
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Vị trí chèn không phải là "có".** `bisect_left` trả vị trí ngay cả khi số hiệu không có (và có thể bằng `len`): phải so phần tử tại vị trí đó.

**Bẫy 2 — Hai đầu.** Số hiệu nhỏ hơn hoặc lớn hơn mọi số hiệu: không lỗi chỉ số; nhận vào vị trí 0 hoặc cuối.

**Bẫy 3 — Hai cấu trúc luôn khớp.** Sau nhận, phát xong, lỗi: `codes` luôn bằng `sorted(code_set)`.

**Bẫy 4 — Hàng loạt có số hiệu sai.** Một số hiệu sai làm cả lượt báo lỗi; danh sách rỗng báo `Chưa nhập số hiệu nào`.

**Bẫy 5 — Kho tổng.** 60.000 lần tra trên 300.000 số hiệu trong 2 giây; `has_list` không dùng `in`, không vòng lặp.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Giải thuật `has_list` và `deliver` từng bước; chạy tay với một số hiệu có và một số hiệu lớn hơn mọi số hiệu.
- Bảng số đo chức năng 5 trên máy bạn (ghi phiên bản Python): thời gian, bộ nhớ; Big-O tra, nhận, phát xong của list xếp sẵn và set.
- Khi nào nên chọn list xếp sẵn dù chậm hơn set (gợi ý: in theo thứ tự, tìm số hiệu kế tiếp, bộ nhớ); đề xuất cho bưu cục.

**(2) Triển khai code**

- Viết các hàm trong `buu_gui.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session20_TH06`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-20-thuc-hanh-cli/bai-06 rồi chép các tệp vào kho: `buu_gui.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
