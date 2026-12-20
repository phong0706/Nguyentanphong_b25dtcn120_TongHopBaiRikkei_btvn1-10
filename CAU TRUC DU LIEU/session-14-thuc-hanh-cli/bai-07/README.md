# Hệ thống tìm vé xe khách còn chỗ theo tuyến của Vexere

### 1. Bối cảnh & Vấn đề

![Khách Vexere tìm chuyến xe khách còn chỗ từ Hà Nội đi Sa Pa](minh_hoa.png)

*Khách Vexere tìm chuyến xe khách còn chỗ từ Hà Nội đi Sa Pa*

Trên **Vexere**, khách nhập điểm đi, điểm đến để xem các chuyến **còn chỗ**, rồi giữ chỗ. Mỗi ngày có hàng chục nghìn chuyến của hàng trăm nhà xe; dịp lễ, hàng triệu lượt tìm và giữ chỗ dồn vào vài giờ.

Bản đầu tiên lưu mọi chuyến trong một list và mỗi lần tìm, mỗi lần giữ chỗ đều duyệt cả list: đúng nhưng chậm dần khi số chuyến tăng. Đội kỹ thuật cần **hai giải pháp cùng giao diện** `SearchV1`, `SearchV2` để so sánh bằng số đo; giải pháp 2 không được duyệt mọi chuyến ở mỗi lần tìm hay giữ chỗ.

Bạn xây dựng module **"Vexere Route Search CLI"**.

### 2. Yêu cầu nghiệp vụ

Quầy mẫu `make_station()` có 6 chuyến; `route_key`, `Station`, `make_station`, `workload` có sẵn. Tên điểm không phân biệt hoa thường, bỏ khoảng trắng hai đầu.

**Chức năng 1 — Tìm chuyến còn chỗ** theo thứ tự chuyến.

**Chức năng 2 — Giữ chỗ** (1 đến 5 vé).

**Chức năng 3 — Chọn giải pháp** (menu phụ), giữ nguyên chuyến và số chỗ.

**Chức năng 4 — Đo** với n = 2.000, 4.000, 8.000.

**Chức năng 5 — Thoát.**

Giao diện: `find(origin, dest)`, `book(trip_id, qty)`, `snapshot()` (thông báo lỗi trong docstring `SearchV1`). Không tìm thấy chuyến còn chỗ in `Không có chuyến còn chỗ từ <đi> đến <đến>`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== VEXERE - TÌM VÉ XE KHÁCH =====
1. Tìm chuyến còn chỗ
2. Giữ chỗ
3. Chọn giải pháp tìm kiếm
4. Đo so sánh hai giải pháp
5. Thoát
Chọn chức năng (1-5): 1
Điểm đi: Hà Nội
Điểm đến: Sa Pa
Còn chỗ: VX101 (4 chỗ), VX104 (12 chỗ)

[menu chính]
Chọn chức năng (1-5): 2
Mã chuyến: vx101
Số vé: 2
Đã giữ chỗ trên VX101. Còn 2 chỗ.

[menu chính]
Chọn chức năng (1-5): 2
Mã chuyến: VX101
Số vé: 3
Lỗi: Chuyến VX101 chỉ còn 2 chỗ

[menu chính]
Chọn chức năng (1-5): 2
Mã chuyến: VX104
Số vé: 7
Lỗi: Số vé phải từ 1 đến 5

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 4 in dạng sau (máy soạn đề, Python 3.13):

```plaintext
n | giải pháp 1 (ms) | giải pháp 2 (ms)
2000 | 185.2 | 6.1
4000 | 875.5 | 13.1
8000 | 3208.4 | 28.4
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Chuyến hết chỗ, chiều ngược lại.** `VX103` (0 chỗ) không hiện; Sa Pa → Hà Nội khác Hà Nội → Sa Pa.

**Bẫy 2 — Giữ quá số chỗ.** Báo số chỗ còn, không đổi dữ liệu.

**Bẫy 3 — Đổi giải pháp giữa chừng.** Số chỗ đã giữ được giữ nguyên.

**Bẫy 4 — Dữ liệu lớn.** Giải pháp 2 với 100.000 chuyến (100.000 lần tìm và giữ chỗ) trong 2 giây.

**Bẫy 5 — Nhập sai.** Số vé ngoài 1–5 hoặc không phải số, mã chuyến không có, menu phụ và menu chính sai.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Đề xuất hai giải pháp (ý tưởng, hình dữ liệu sau khi tạo quầy mẫu, mã giả); số chuyến bị duyệt mỗi lần tìm, mỗi lần giữ chỗ ở mỗi giải pháp.
- Bảng so sánh 5 tiêu chí (tốc độ, bộ nhớ, độ dễ đọc, dễ bảo trì, phù hợp bối cảnh) kèm số đo chức năng 4 trên máy bạn; chọn giải pháp và giải thích.

**(2) Triển khai code**

- Viết các hàm trong `tim_ve.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 5 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session14_TH07`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-14-thuc-hanh-cli/bai-07 rồi chép các tệp vào kho: `tim_ve.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
