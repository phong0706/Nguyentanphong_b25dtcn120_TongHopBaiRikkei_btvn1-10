# Hệ thống lịch giao đơn thuốc trong ngày của Long Châu

### 1. Bối cảnh & Vấn đề

![Nhân viên điều phối Long Châu xem lịch giao đơn từ hai kho](minh_hoa.png)

*Nhân viên điều phối Long Châu xem lịch giao đơn từ hai kho*

Chuỗi nhà thuốc **Long Châu** giao đơn thuốc trong ngày từ hai kho: kho A ở Quận 1 và kho B ở Thủ Đức. Mỗi kho tự nhận đơn và **luôn giữ danh sách đơn theo giờ giao**. Đội tài xế dùng chung nên điều phối viên cần **một lịch giao chung** theo giờ.

Bản thử nghiệm nối hai danh sách rồi gọi `sort()` trên list của kho A, nên danh sách gốc của kho bị xáo trộn và hai đơn cùng giờ lúc thì đơn kho A trước, lúc thì đơn kho B trước. Đội kỹ thuật yêu cầu **tự viết phép trộn** hai danh sách đã xếp (Session 17) trên **list mới**: cùng giờ thì đơn kho A đi trước, và in **số phép so sánh** để đối chiếu với lý thuyết.

Bạn xây dựng module **"Long Châu Delivery Merge CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_sources()` cho hai kho, mỗi đơn là cặp `(giờ giao, mã đơn)`. Mã đơn dạng `LC` và 4 chữ số, không phân biệt hoa thường, không trùng giữa hai kho. Giờ giao `HH:MM` từ 06:00 đến 22:00 (`check_time` có sẵn).

**Chức năng 1 — Xem đơn của hai kho.**

**Chức năng 2 — Thêm đơn** vào kho A hoặc B (in `Đã thêm <mã> vào kho <A/B>`); giờ mới không được sớm hơn đơn cuối của kho để kho luôn đã xếp.

**Chức năng 3 — Xem lịch giao chung** và dòng `Tổng <n> đơn, <c> phép so sánh`.

**Chức năng 4 — Xem k đơn sớm nhất** (k từ 1 đến tổng số đơn).

**Chức năng 5 — Thoát** (in tổng số đơn).

Thông báo lỗi (in sau `Lỗi: `): `Mã đơn phải có dạng LC và 4 chữ số`, `Mã đơn đã có: <mã>`, `Giờ giao phải có dạng HH:MM từ 06:00 đến 22:00`, `Giờ giao không được sớm hơn đơn cuối của kho (<giờ>)`, `Kho phải là A hoặc B`, `Số đơn phải từ 1 đến <n>`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== LONG CHÂU - LỊCH GIAO ĐƠN THUỐC =====
1. Xem đơn của hai kho
2. Thêm đơn vào một kho
3. Xem lịch giao chung
4. Xem k đơn sớm nhất
5. Thoát
Chọn chức năng (1-5): 1
Kho A (Quận 1):
1. 08:00 | LC1001
2. 09:30 | LC1003
3. 11:15 | LC1006
Kho B (Thủ Đức):
1. 07:45 | LC1002
2. 09:30 | LC1004
3. 10:00 | LC1005
4. 13:20 | LC1007

[menu chính]
Chọn chức năng (1-5): 2
Kho (A/B): A
Mã đơn: lc1008
Giờ giao (HH:MM): 12:00
Đã thêm LC1008 vào kho A

[menu chính]
Chọn chức năng (1-5): 2
Kho (A/B): b
Mã đơn: LC1004
Giờ giao (HH:MM): 14:00
Lỗi: Mã đơn đã có: LC1004

[menu chính]
Chọn chức năng (1-5): 2
Kho (A/B): B
Mã đơn: LC1009
Giờ giao (HH:MM): 12:30
Lỗi: Giờ giao không được sớm hơn đơn cuối của kho (13:20)

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Cùng giờ.** `LC1003` (kho A) và `LC1004` (kho B) cùng 09:30: `LC1003` luôn đứng trước.

**Bẫy 2 — Một kho rỗng.** Trộn với kho rỗng trả list mới đúng bằng kho kia, 0 phép so sánh.

**Bẫy 3 — Không sửa kho.** Xem lịch chung xong, hai kho vẫn nguyên; kết quả không phải chính list của một kho.

**Bẫy 4 — Giữ kho đã xếp.** Đơn mới sớm hơn đơn cuối của kho bị từ chối; mã trùng ở kho kia cũng bị từ chối.

**Bẫy 5 — Ngày cao điểm.** Trộn hai kho 100.000 đơn mỗi kho trong 2 giây; không dùng `sort()`, `sorted()`.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Giải thuật trộn từng bước (B1, B2, …) và lưu đồ; chạy tay trên dữ liệu mẫu: `i`, `j`, đơn được lấy và số phép so sánh ở mỗi bước (6 phép).
- Với hai kho n và m đơn: số phép so sánh ít nhất, nhiều nhất; Big-O thời gian và bộ nhớ phụ của phép trộn.
- Vì sao điều kiện `<=` (không phải `<`) bảo đảm cùng giờ thì kho A trước.

**(2) Triển khai code**

- Viết các hàm trong `don_giao.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session18_TH01`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-18-thuc-hanh-cli/bai-01 rồi chép các tệp vào kho: `don_giao.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
