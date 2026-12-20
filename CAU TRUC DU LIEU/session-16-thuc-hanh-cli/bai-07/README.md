# Hệ thống lịch hẹn khám trong ngày của Vinmec

### 1. Bối cảnh & Vấn đề

![Điều dưỡng Vinmec gọi bệnh nhân theo giờ hẹn khám](minh_hoa.png)

*Điều dưỡng Vinmec gọi bệnh nhân theo giờ hẹn khám*

Ở khoa khám bệnh **Vinmec**, lịch hẹn trong ngày luôn phải theo **giờ khám** để điều dưỡng gọi đúng người; cùng giờ thì mã hẹn nhỏ hơn được gọi trước. Lịch hẹn mới đến liên tục từ tổng đài và ứng dụng, mỗi ngày một bệnh viện lớn có hàng nghìn lượt.

Bản đầu tiên thêm lịch hẹn vào cuối rồi **xếp lại cả lịch** sau mỗi lần thêm: đúng nhưng chậm dần khi lịch dài. Đội kỹ thuật cần **hai giải pháp cùng giao diện** `ScheduleV1`, `ScheduleV2` để so sánh bằng số đo; giải pháp 2 không được xếp lại cả lịch ở mỗi lần thêm.

Bạn xây dựng module **"Vinmec Appointments CLI"**.

### 2. Yêu cầu nghiệp vụ

Lịch mẫu `make_schedule()` có 4 lịch hẹn; `check_code`, `check_time`, `make_schedule` có sẵn. Mã hẹn dạng `VM` và 4 chữ số; giờ khám `HH:MM` từ 07:00 đến 17:00.

**Chức năng 1 — Xem lịch** (`1. 07:45 | VM1002`).

**Chức năng 2 — Thêm lịch hẹn** (in `Đã thêm, đứng thứ <k> trong lịch`).

**Chức năng 3 — Gọi bệnh nhân tiếp theo** (lấy ra lịch sớm nhất).

**Chức năng 4 — Chọn giải pháp** (menu phụ; giữ nguyên lịch hiện có).

**Chức năng 5 — Đo** thời gian thêm n = 100, 200, 400 lịch hẹn.

**Chức năng 6 — Thoát.**

Giao diện: `add(code, time)`, `pop_next()`, `snapshot()` (thông báo lỗi trong docstring `ScheduleV1`), và hàm `switch(schedule, which)` (`Giải pháp phải là 1 hoặc 2`).

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== VINMEC - LỊCH HẸN KHÁM =====
1. Xem lịch hẹn
2. Thêm lịch hẹn
3. Gọi bệnh nhân tiếp theo
4. Chọn giải pháp
5. Đo so sánh hai giải pháp
6. Thoát
Chọn chức năng (1-6): 1
1. 07:45 | VM1002
2. 08:30 | VM1001
3. 08:30 | VM1004
4. 10:15 | VM1003

[menu chính]
Chọn chức năng (1-6): 2
Mã hẹn: vm1005
Giờ khám (HH:MM): 07:00
Đã thêm, đứng thứ 1 trong lịch

[menu chính]
Chọn chức năng (1-6): 2
Mã hẹn: VM1001
Giờ khám (HH:MM): 09:00
Lỗi: Mã hẹn đã có: VM1001

[menu chính]
Chọn chức năng (1-6): 2
Mã hẹn: VM1006
Giờ khám (HH:MM): 17:30
Lỗi: Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 5 in dạng sau (máy soạn đề, Python 3.13.18):

```plaintext
n | giải pháp 1 (ms) | giải pháp 2 (ms)
100 | 8.7 | 0.3
200 | 51.3 | 0.9
400 | 456.5 | 3.4
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Cùng giờ.** `VM1001` và `VM1004` cùng 08:30: `VM1001` trước; vị trí trả về đúng cả khi chèn vào giữa nhóm cùng giờ.

**Bẫy 2 — Hai giải pháp cùng kết quả.** Cùng chuỗi thao tác (kể cả lỗi) cho cùng vị trí, cùng thông báo, cùng lịch.

**Bẫy 3 — Đổi giải pháp giữa chừng.** Lịch, mã đã dùng giữ nguyên.

**Bẫy 4 — Dữ liệu lớn.** Giải pháp 2 thêm 5.000 lịch hẹn trong 2 giây; không dùng `sort()`, `sorted()`.

**Bẫy 5 — Nhập sai.** Mã sai dạng hoặc trùng, giờ ngoài 07:00–17:00, gọi khi lịch trống, menu phụ và menu chính sai.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Đề xuất hai giải pháp (ý tưởng, hình lịch sau khi thêm `VM1005` lúc 07:00 vào lịch mẫu, mã giả); số phép so sánh mỗi lần thêm của mỗi giải pháp theo n.
- Bảng so sánh 5 tiêu chí (tốc độ, bộ nhớ, độ dễ đọc, dễ bảo trì, phù hợp bối cảnh) kèm số đo chức năng 5 trên máy bạn; chọn giải pháp và giải thích.

**(2) Triển khai code**

- Viết các hàm trong `lich_hen.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 5 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session16_TH07`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-16-thuc-hanh-cli/bai-07 rồi chép các tệp vào kho: `lich_hen.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
