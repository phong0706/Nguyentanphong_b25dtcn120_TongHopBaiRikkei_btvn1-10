# Hệ thống danh sách chờ nâng hạng ghế của Vietnam Airlines

### 1. Bối cảnh & Vấn đề

![Nhân viên quầy Vietnam Airlines xem danh sách chờ nâng hạng](minh_hoa.png)

*Nhân viên quầy Vietnam Airlines xem danh sách chờ nâng hạng*

Trước mỗi chuyến bay, quầy làm thủ tục của **Vietnam Airlines** nhận đăng ký chờ **nâng hạng lên ghế Thương gia**. Khi còn ghế trống, ghế được cấp theo thứ tự ưu tiên: **hạng thẻ** cao trước (Bạch kim, Vàng, Titan, Bạc, Thường), cùng hạng thì **điểm tích lũy** cao trước, cùng điểm thì **check-in sớm** trước, cuối cùng theo mã hành khách.

Bản thử nghiệm xếp theo **tên hạng thẻ** như một chuỗi, nên "Bạc" đứng trên "Bạch kim" và "Thường" đứng trên "Vàng"; ngoài ra dùng `reverse=True` làm giờ check-in cũng bị đảo. Đội kỹ thuật yêu cầu một lần **`sorted` với khóa tuple** (Session 17): hạng thẻ đổi thành **số thứ tự** qua một bảng tra (`dict`, Session 13), chỉ đổi dấu điểm để giảm dần.

Bạn xây dựng module **"Vietnam Airlines Upgrade Waitlist CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_waitlist()` có 7 hành khách `(mã, tên, hạng thẻ, điểm, giờ check-in)`; `TIERS`, `TIER_RANK` có sẵn. Mã dạng `VN` và 4 chữ số; hạng thẻ không phân biệt hoa thường; điểm nguyên 0 đến 10.000.000; giờ `HH:MM`.

**Chức năng 1 — Xem danh sách ưu tiên.**

**Chức năng 2 — Thêm hành khách chờ** (lỗi kiểm tra theo thứ tự: mã, trùng mã, tên, hạng, điểm, giờ).

**Chức năng 3 — Cấp ghế Thương gia**: nhập số ghế trống k, cấp cho k người đầu danh sách ưu tiên, xóa họ khỏi danh sách chờ (người còn lại giữ thứ tự đăng ký), in `Còn <n> hành khách chờ`.

**Chức năng 4 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `): `Mã hành khách phải có dạng VN và 4 chữ số`, `Hành khách đã trong danh sách chờ: <mã>`, `Tên hành khách không được để trống`, `Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường`, `Điểm tích lũy phải là số nguyên từ 0 đến 10000000`, `Giờ check-in phải có dạng HH:MM`, `Số ghế phải từ 1 đến <n>`, `Danh sách chờ đang trống`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== VIETNAM AIRLINES - CHỜ NÂNG HẠNG VN220 =====
1. Xem danh sách ưu tiên
2. Thêm hành khách chờ
3. Cấp ghế Thương gia
4. Thoát
Chọn chức năng (1-4): 1
1. VN1003 Chi | Bạch kim | 150000 điểm | 07:20
2. VN1007 Khánh | Vàng | 120000 điểm | 07:05
3. VN1004 Dũng | Vàng | 88000 điểm | 06:30
4. VN1002 Bình | Vàng | 88000 điểm | 06:55
5. VN1005 Giang | Titan | 61000 điểm | 06:10
6. VN1001 An | Bạc | 52000 điểm | 06:40
7. VN1006 Hà | Thường | 0 điểm | 06:05

[menu chính]
Chọn chức năng (1-4): 2
Mã hành khách: vn1008
Tên: Long
Hạng thẻ: VÀNG
Điểm tích lũy: 88000
Giờ check-in (HH:MM): 06:30
Đã thêm VN1008

[menu chính]
Chọn chức năng (1-4): 2
Mã hành khách: VN1009
Tên: Mai
Hạng thẻ: Kim cương
Điểm tích lũy: 100
Giờ check-in (HH:MM): 07:00
Lỗi: Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường

[menu chính]
Chọn chức năng (1-4): 2
Mã hành khách: VN1002
Tên: Bình
Hạng thẻ: Vàng
Điểm tích lũy: 1
Giờ check-in (HH:MM): 06:00
Lỗi: Hành khách đã trong danh sách chờ: VN1002

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Hạng thẻ là chữ.** So sánh chuỗi tên hạng cho thứ tự sai; phải tra số thứ tự.

**Bẫy 2 — Bằng nhau nhiều tầng.** `VN1004` và `VN1002` cùng Vàng, cùng 88.000 điểm: check-in 06:30 trước 06:55; cùng cả giờ thì mã nhỏ trước.

**Bẫy 3 — Không đảo tiêu chí tăng dần.** Không dùng `reverse=True`; chỉ đổi dấu điểm.

**Bẫy 4 — Cấp ghế.** Số ghế sai, danh sách trống; người còn lại giữ thứ tự đăng ký; danh sách ưu tiên không sửa danh sách gốc.

**Bẫy 5 — Chuyến lớn.** Xếp 30.000 hành khách trong 2 giây; không dùng `list.sort()`.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Khóa tuple của `priority_list` và cách Python so từng phần; chạy tay trên 7 hành khách mẫu (khóa của từng người, thứ tự kết quả).
- Kết quả sai cụ thể khi so tên hạng thẻ như chuỗi, và khi dùng khóa `(hạng, điểm, giờ)` kèm `reverse=True`.
- Big-O của `priority_list` và của `upgrade`; vì sao tra `TIER_RANK` là O(1).

**(2) Triển khai code**

- Viết các hàm trong `nang_hang.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session18_TH06`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-18-thuc-hanh-cli/bai-06 rồi chép các tệp vào kho: `nang_hang.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
