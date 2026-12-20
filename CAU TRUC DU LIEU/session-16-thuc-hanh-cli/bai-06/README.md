# Hệ thống hàng chờ pha chế của The Coffee House

### 1. Bối cảnh & Vấn đề

![Barista The Coffee House xem hàng chờ đơn theo giờ đặt](minh_hoa.png)

*Barista The Coffee House xem hàng chờ đơn theo giờ đặt*

Ở quầy pha chế **The Coffee House**, đơn đến từ quầy, ứng dụng và đối tác giao hàng. Máy nhận đơn theo thứ tự đến máy, nhưng barista phải pha theo **giờ đặt**: đơn ứng dụng đặt trước có thể đến máy muộn vài giây. Vì vậy hàng chờ **gần như đã theo giờ**, chỉ vài đơn lệch. Đội kỹ thuật chọn **Insertion sort** (Session 15) và cần số đo để thuyết phục quản lý, so với Selection sort mà bản cũ đang dùng.

Bạn xây dựng module **"The Coffee House Barista Queue CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_orders()` có 5 đơn `(mã, giờ đặt, món)`. Thứ tự pha: giờ đặt tăng dần, cùng giờ thì mã nhỏ hơn trước. Mã dạng `CH` và 3 chữ số (không phân biệt hoa thường); giờ `HH:MM` từ 07:00 đến 22:00.

**Chức năng 1 — Xem hàng chờ** (`1. 08:05 | CH101 | Cà phê sữa đá`; trống thì `Không có đơn chờ`).

**Chức năng 2 — Nhận đơn.**

**Chức năng 3 — Pha xong đơn sớm nhất** (lấy ra khỏi hàng, in `Mời nhận <mã>: <món> (đặt lúc <giờ>)`).

**Chức năng 4 — Đo hai cách xếp** với n = 1.000, 2.000, 4.000 đơn gần xếp xong: thời gian Insertion, Selection (`timeit`) và số byte của list chép (`sys.getsizeof`).

**Chức năng 5 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `): `Mã đơn phải có dạng CH và 3 chữ số`, `Mã đơn đã có: <mã>`, `Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00`, `Tên món không được để trống`, `Không có đơn chờ`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== THE COFFEE HOUSE - HÀNG CHỜ PHA CHẾ =====
1. Xem hàng chờ
2. Nhận đơn
3. Pha xong đơn sớm nhất
4. Đo hai cách xếp
5. Thoát
Chọn chức năng (1-5): 1
1. 08:05 | CH101 | Cà phê sữa đá
2. 08:06 | CH104 | Bạc xỉu
3. 08:07 | CH102 | Trà đào
4. 08:07 | CH103 | Latte
5. 08:10 | CH105 | Cold brew

[menu chính]
Chọn chức năng (1-5): 2
Mã đơn: ch106
Giờ đặt (HH:MM): 08:03
Món: Matcha
Đã nhận CH106

[menu chính]
Chọn chức năng (1-5): 2
Mã đơn: CH101
Giờ đặt (HH:MM): 08:10
Món: Trà sữa
Lỗi: Mã đơn đã có: CH101

[menu chính]
Chọn chức năng (1-5): 2
Mã đơn: CH107
Giờ đặt (HH:MM): 6:30
Món: Espresso
Lỗi: Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 4 in dạng sau (máy soạn đề, Python 3.13.18):

```plaintext
n | Insertion (ms) | Selection (ms) | bản chép (byte)
1000 | 0.4 | 39.4 | 8056
2000 | 0.8 | 157.7 | 16056
4000 | 1.9 | 674.9 | 32056
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Đơn đặt sớm đến muộn.** `CH104` (08:06) nhận sau `CH102` (08:07) nhưng pha trước.

**Bẫy 2 — Cùng giờ.** `CH102` và `CH103` cùng 08:07: `CH102` trước.

**Bẫy 3 — Dữ liệu sai, hàng trống.** Mã sai dạng hoặc trùng, giờ ngoài 07:00–22:00, món trống; pha khi hàng trống.

**Bẫy 4 — Đo đúng.** Hai cách xếp cùng một đầu vào; Insertion trên hàng gần xếp phải nhanh hơn Selection nhiều lần, và khi n gấp đôi Selection tăng gần 4 lần.

**Bẫy 5 — Không sửa hàng chờ khi xem**; không dùng `sort()`, `sorted()`.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Số phép so sánh của Insertion và Selection trên hàng chờ gần xếp (chỉ vài đơn lệch) theo n; giải thích bảng số đo chức năng 4 trên máy bạn (ghi phiên bản Python).
- Bộ nhớ phụ của việc xếp trên bản chép (đọc cột byte): tăng thế nào theo n; khi nào nên xếp tại chỗ thay vì chép.

**(2) Triển khai code**

- Viết các hàm trong `hang_cho_pha.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 5 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session16_TH06`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-16-thuc-hanh-cli/bai-06 rồi chép các tệp vào kho: `hang_cho_pha.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
