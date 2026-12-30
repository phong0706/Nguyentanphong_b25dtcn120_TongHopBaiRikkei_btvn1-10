# Hệ thống tính tốc độ bốc dỡ nhỏ nhất ở cảng Gemadept

### 1. Bối cảnh & Vấn đề

![Điều độ viên cảng Gemadept tính tốc độ bốc dỡ](minh_hoa.png)

*Điều độ viên cảng Gemadept tính tốc độ bốc dỡ*

Một bến của cảng **Gemadept** có hàng chờ gồm nhiều tàu, mỗi tàu chở một số container. Bến làm **lần lượt từng tàu**; với tốc độ `s` container mỗi giờ, tàu có `c` container cần `ceil(c / s)` giờ (giờ lẻ vẫn tính tròn một giờ). Điều độ viên cần **tốc độ nhỏ nhất** để xong cả hàng chờ trong số giờ cho phép (tốc độ cao tốn thêm cần cẩu, nhân công).

Bản đầu tiên thử `s = 1, 2, 3, …` đến khi kịp: đúng nhưng rất chậm. Có ý kiến: tốc độ càng lớn thì số giờ càng ít, nên có thể **tìm nhị phân trên tốc độ** (Session 19). Cần **hai giải pháp cùng kết quả** `min_speed_v1`, `min_speed_v2`, đổi được giữa chừng, và **đo**.

Bạn xây dựng module **"Gemadept Berth Speed CLI"**.

### 2. Yêu cầu nghiệp vụ

`make_ships()` cho hàng chờ `(mã tàu, số container)`; `hours_needed(ships, speed)` có sẵn. Hai hàm trả `(tốc độ, số lần gọi hours_needed)`.

- **Chức năng 1 — Xem hàng chờ cập bến.**

- **Chức năng 2 — Thêm tàu** vào cuối hàng chờ (mã `GMD` và 2 chữ số, số container 1 đến 5.000), in `Đã thêm <mã>`.

- **Chức năng 3 — Chọn giải pháp** (menu phụ; chương trình bắt đầu với giải pháp 2).

- **Chức năng 4 — Tìm tốc độ nhỏ nhất** cho số giờ nhập vào: in số giờ của từng tàu, `Tốc độ nhỏ nhất: <s> container/giờ, tổng <h>/<T> giờ` và `Giải pháp <g>: <k> lần kiểm tra`.

- **Chức năng 5 — Đo** n = 100, 200, 400 tàu, số giờ cho phép 3n.

- **Chức năng 6 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `): `Giải pháp phải là 1 hoặc 2`, `Số giờ phải là số nguyên từ 1 đến 10000`, `Không thể xong <n> tàu trong <T> giờ`, `Chưa có tàu nào`, `Mã tàu phải có dạng GMD và 2 chữ số`, `Mã tàu đã có: <mã>`, `Số container phải là số nguyên từ 1 đến 5000`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== GEMADEPT - TỐC ĐỘ BỐC DỠ NHỎ NHẤT =====
1. Xem hàng chờ cập bến
2. Thêm tàu
3. Chọn giải pháp
4. Tìm tốc độ nhỏ nhất
5. Đo so sánh hai giải pháp
6. Thoát
Chọn chức năng (1-6): 1
GMD01 | 340 container
GMD02 | 125 container
GMD03 | 610 container
GMD04 | 90 container
GMD05 | 455 container

[menu chính]
Chọn chức năng (1-6): 4
Số giờ cho phép: 20
GMD01 | 340 container | 4 giờ
GMD02 | 125 container | 2 giờ
GMD03 | 610 container | 7 giờ
GMD04 | 90 container | 1 giờ
GMD05 | 455 container | 6 giờ
Tốc độ nhỏ nhất: 90 container/giờ, tổng 20/20 giờ
Giải pháp 2: 10 lần kiểm tra

[menu chính]
Chọn chức năng (1-6): 3
1. Thử lần lượt
2. Tìm nhị phân trên tốc độ
Chọn giải pháp (1-2): 7
Lỗi: Giải pháp phải là 1 hoặc 2

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 5 in dạng sau (máy soạn đề, Python 3.13.18):

```plaintext
n | giải pháp 1 (ms) | giải pháp 2 (ms) | kiểm tra 1 | kiểm tra 2
100 | 4.5 | 0.1 | 894 | 13
200 | 7.8 | 0.1 | 876 | 13
400 | 17.4 | 0.2 | 941 | 12
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Đúng nhỏ nhất.** Kết quả `s` phải kịp, còn `s - 1` thì không kịp.

**Bẫy 2 — Số giờ bằng số tàu.** Mỗi tàu đúng 1 giờ: tốc độ bằng tàu lớn nhất (610).

**Bẫy 3 — Không thể.** Số giờ ít hơn số tàu, hoặc chưa có tàu: báo lỗi, không lặp mãi.

**Bẫy 4 — Hai giải pháp cùng kết quả.** Trên 300 hàng chờ ngẫu nhiên.

**Bẫy 5 — Cao điểm.** Giải pháp 2 với 100.000 tàu trong 3 giây, tối đa 13 lần kiểm tra.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Đề xuất hai giải pháp (ý tưởng, mã giả); bảng `hours_needed` với vài tốc độ trên dữ liệu mẫu để thấy tính đơn điệu; vì sao đoạn tìm là [1, tàu lớn nhất].
- Giải thuật giải pháp 2 từng bước kèm câu bất biến của `best`; chạy tay với số giờ 20.
- Bảng so sánh 5 tiêu chí (tốc độ, bộ nhớ, độ dễ đọc, dễ bảo trì, phù hợp bối cảnh) kèm số đo chức năng 5 trên máy bạn; Big-O hai giải pháp; chọn giải pháp và giải thích.

**(2) Triển khai code**

- Viết các hàm trong `toc_do_boc_do.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 5 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session20_TH08`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-20-thuc-hanh-cli/bai-08 rồi chép các tệp vào kho: `toc_do_boc_do.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
