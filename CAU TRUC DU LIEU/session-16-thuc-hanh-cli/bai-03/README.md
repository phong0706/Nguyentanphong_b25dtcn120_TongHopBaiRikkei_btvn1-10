# Hệ thống lịch suất chiếu của Galaxy Cinema

### 1. Bối cảnh & Vấn đề

![Khách xem lịch suất chiếu Galaxy Cinema theo giờ và theo ghế trống](minh_hoa.png)

*Khách xem lịch suất chiếu Galaxy Cinema theo giờ và theo ghế trống*

Ở quầy vé **Galaxy Cinema**, màn hình lịch chiếu cho khách chọn xem các suất **theo giờ chiếu** (sớm trước) hoặc **theo ghế trống** (nhiều ghế trước, để nhóm đông tìm suất dễ). Sau mỗi lần bán vé, số ghế trống đổi và lịch được xếp lại; phần lớn thời gian lịch **chỉ lệch một, hai suất**.

Nhóm kỹ thuật chọn **Bubble sort có cờ dừng sớm** (Session 15) và in số lượt đã chạy để theo dõi: lịch đã xếp phải dừng sau 1 lượt. Lịch gốc theo thứ tự nhập suất không được thay đổi khi xem.

Bạn xây dựng module **"Galaxy Showtimes CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_shows()` có 5 suất `[mã, tên phim, giờ, số ghế trống]`. Mã suất không phân biệt hoa thường.

**Chức năng 1 — Xem suất chiếu**, menu phụ: `1. Theo giờ chiếu` (giờ tăng dần), `2. Theo ghế trống` (giảm dần); cùng khóa thì theo mã. Suất 0 ghế in `Hết vé`. Cuối danh sách in `(xếp xong sau <k> lượt)`.

**Chức năng 2 — Thêm suất** (giờ `HH:MM` từ 08:00 đến 23:59; ghế 0 đến 200).

**Chức năng 3 — Đặt vé** (1 đến 10 vé).

**Chức năng 4 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `): `Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59`, `Mã suất trống hoặc đã có: <mã>`, `Tên phim không được để trống`, `Số ghế phải là số nguyên từ 0 đến 200`, `Số vé phải từ 1 đến 10`, `Suất <mã> chỉ còn <k> ghế`, `Không có suất <mã>`. Menu phụ sai: `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.`

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====
1. Xem suất chiếu
2. Thêm suất chiếu
3. Đặt vé
4. Thoát
Chọn chức năng (1-4): 1
1. Theo giờ chiếu
2. Theo ghế trống
Xếp theo (1-2): 1
S2 | 09:15 | Lật Mặt 8 | 120 ghế trống
S4 | 10:45 | Hoạt hình Tí Hon | Hết vé
S3 | 14:00 | Mắt Biếc 2 | 5 ghế trống
S1 | 19:30 | Mắt Biếc 2 | 42 ghế trống
S5 | 21:50 | Lật Mặt 8 | 42 ghế trống
(xếp xong sau 3 lượt)

[menu chính]
Chọn chức năng (1-4): 1
1. Theo giờ chiếu
2. Theo ghế trống
Xếp theo (1-2): 2
S2 | 09:15 | Lật Mặt 8 | 120 ghế trống
S1 | 19:30 | Mắt Biếc 2 | 42 ghế trống
S5 | 21:50 | Lật Mặt 8 | 42 ghế trống
S3 | 14:00 | Mắt Biếc 2 | 5 ghế trống
S4 | 10:45 | Hoạt hình Tí Hon | Hết vé
(xếp xong sau 3 lượt)

[menu chính]
Chọn chức năng (1-4): 1
1. Theo giờ chiếu
2. Theo ghế trống
Xếp theo (1-2): 3
Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.

[menu chính]
Chọn chức năng (1-4): 2
Mã suất: s6
Tên phim: Thám tử Kiên
Giờ chiếu (HH:MM): 16:20
Số ghế trống: 80
Đã thêm suất S6

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Cùng khóa.** `S1` và `S5` cùng 42 ghế trống: `S1` trước.

**Bẫy 2 — Dừng sớm.** Lịch đã xếp chỉ chạy 1 lượt; lệch một cặp kề nhau chạy 2 lượt.

**Bẫy 3 — Giờ sai.** `07:59`, `24:00`, `9:15`, `09:60`, `09-15`, chữ.

**Bẫy 4 — Đặt quá số ghế.** Suất hết vé, đặt 0 hoặc 11 vé, mã không có; lỗi không đổi số ghế.

**Bẫy 5 — Không sửa lịch gốc.** Xem theo hai cách liên tiếp, lịch gốc vẫn theo thứ tự nhập; không dùng `sort()`, `sorted()`.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Hàm "suất a đứng trước suất b" cho mỗi cách xếp; giải thuật Bubble sort có cờ từng bước và lưu đồ.
- Chạy tay xếp theo giờ trên 5 suất mẫu: list và cờ sau mỗi lượt; vì sao lượt cuối không đổi chỗ mà vẫn phải chạy.

**(2) Triển khai code**

- Viết các hàm trong `suat_chieu.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session16_TH03`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-16-thuc-hanh-cli/bai-03 rồi chép các tệp vào kho: `suat_chieu.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
