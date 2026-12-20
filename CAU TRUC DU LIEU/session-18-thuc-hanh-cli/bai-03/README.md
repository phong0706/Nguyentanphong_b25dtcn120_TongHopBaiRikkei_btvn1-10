# Hệ thống lịch suất chiếu trong ngày của CGV

### 1. Bối cảnh & Vấn đề

![Khách hàng CGV chọn suất chiếu trên màn hình quầy vé](minh_hoa.png)

*Khách hàng CGV chọn suất chiếu trên màn hình quầy vé*

Ở rạp **CGV**, màn hình quầy vé cho khách xem lịch suất chiếu trong ngày theo ba cách: **theo giờ chiếu**, **suất còn nhiều ghế trống nhất** (cho nhóm đông người) và **theo tên phim**. Mỗi cách có tiêu chí phụ rõ ràng để hai suất "bằng nhau" luôn hiện cùng một thứ tự.

Bản thử nghiệm dùng khóa `(ghế trống, giờ)` kèm `reverse=True` cho tiêu chí 2, nên các suất cùng số ghế hiện **giờ muộn trước giờ sớm**, và gọi `shows.sort()` làm lịch gốc mất thứ tự lên lịch. Đội kỹ thuật yêu cầu dùng **`sorted` với khóa tuple** (Session 17): xếp một lần, chỉ đổi dấu phần cần giảm dần, không sửa lịch gốc.

Bạn xây dựng module **"CGV Showtimes CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_shows()` có 6 suất, mỗi suất là `[mã, phim, giờ, phòng, ghế trống]`. Mã suất không phân biệt hoa thường.

**Chức năng 1 — Xem lịch theo tiêu chí** (menu phụ): 1 — giờ tăng, cùng giờ phòng tăng; 2 — ghế trống giảm, cùng ghế giờ tăng rồi phòng tăng; 3 — tên phim A-Z, cùng phim giờ tăng.

**Chức năng 2 — Đặt vé** (in `Đã đặt vé suất <mã>, còn <n> ghế`).

**Chức năng 3 — Xem suất còn vé** (theo tiêu chí 1).

**Chức năng 4 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `): `Tiêu chí phải là 1, 2 hoặc 3`, `Không có suất <mã>`, `Suất <mã> đã hết vé`, `Số vé phải từ 1 đến <ghế trống>`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== CGV - LỊCH SUẤT CHIẾU =====
1. Xem lịch theo tiêu chí
2. Đặt vé
3. Xem suất còn vé
4. Thoát
Chọn chức năng (1-4): 1
1. Theo giờ chiếu
2. Nhiều ghế trống nhất
3. Theo tên phim
Chọn tiêu chí (1-3): 1
1. S02 | 09:15 | P1 | Doraemon | 120 ghế
2. S03 | 09:15 | P2 | Lật Mặt 8 | 42 ghế
3. S05 | 14:00 | P2 | Doraemon | 80 ghế
4. S06 | 19:30 | P1 | Mai | 42 ghế
5. S01 | 19:30 | P3 | Lật Mặt 8 | 42 ghế
6. S04 | 21:50 | P1 | Mai | 0 ghế

[menu chính]
Chọn chức năng (1-4): 1
1. Theo giờ chiếu
2. Nhiều ghế trống nhất
3. Theo tên phim
Chọn tiêu chí (1-3): 2
1. S02 | 09:15 | P1 | Doraemon | 120 ghế
2. S05 | 14:00 | P2 | Doraemon | 80 ghế
3. S03 | 09:15 | P2 | Lật Mặt 8 | 42 ghế
4. S06 | 19:30 | P1 | Mai | 42 ghế
5. S01 | 19:30 | P3 | Lật Mặt 8 | 42 ghế
6. S04 | 21:50 | P1 | Mai | 0 ghế

[menu chính]
Chọn chức năng (1-4): 1
1. Theo giờ chiếu
2. Nhiều ghế trống nhất
3. Theo tên phim
Chọn tiêu chí (1-3): 5
Lỗi: Tiêu chí phải là 1, 2 hoặc 3

[menu chính]
Chọn chức năng (1-4): 2
Mã suất: S05
Số vé: 80
Đã đặt vé suất S05, còn 0 ghế

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Cùng ghế trống.** `S03`, `S06`, `S01` cùng 42 ghế: hiện 09:15 rồi 19:30 phòng 1 rồi 19:30 phòng 3; dùng `reverse=True` sẽ đảo cả giờ.

**Bẫy 2 — Cùng giờ.** `S02`, `S03` cùng 09:15: phòng nhỏ hơn trước; `S06`, `S01` cùng 19:30 cũng vậy.

**Bẫy 3 — Không sửa lịch gốc.** Xem lịch theo tiêu chí nào thì lịch gốc vẫn theo thứ tự lên lịch.

**Bẫy 4 — Hết vé.** Suất 0 ghế báo hết vé; đặt quá số ghế trống bị từ chối; suất về 0 ghế không còn trong chức năng 3.

**Bẫy 5 — Cụm rạp lớn.** Xếp 20.000 suất theo mỗi tiêu chí trong 2 giây; mỗi tiêu chí một lần `sorted`, không dùng `reverse`, `sort()`.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Khóa tuple của từng tiêu chí và giải thích Python so sánh hai tuple thế nào; chạy tay tiêu chí 2 trên 6 suất mẫu (khóa của từng suất, thứ tự kết quả).
- Vì sao khóa `(ghế trống, giờ, phòng)` với `reverse=True` cho sai thứ tự ở nhóm cùng 42 ghế (ghi kết quả sai cụ thể).
- Big-O của `sort_shows`; vì sao `sorted` trả list mới còn `list.sort()` trả `None`.

**(2) Triển khai code**

- Viết các hàm trong `suat_chieu.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session18_TH03`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-18-thuc-hanh-cli/bai-03 rồi chép các tệp vào kho: `suat_chieu.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
