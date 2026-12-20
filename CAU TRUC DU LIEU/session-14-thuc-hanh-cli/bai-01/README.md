# Hệ thống thẻ thành viên tích điểm của WinMart

### 1. Bối cảnh & Vấn đề

![Thu ngân WinMart tra điểm thành viên theo số điện thoại khi khách thanh toán](minh_hoa.png)

*Thu ngân WinMart tra điểm thành viên theo số điện thoại khi khách thanh toán*

Ở quầy thu ngân **WinMart**, khách đọc **số điện thoại** để tích điểm và đổi điểm thành viên. Mỗi 1.000 đồng trên hóa đơn được 1 điểm; điểm dùng để trừ tiền ở lần mua sau. Một siêu thị lớn có hàng trăm nghìn thành viên, và giờ cao điểm mỗi quầy tra vài trăm lần, nên mỗi lần tra phải trả lời ngay.

Bản thử nghiệm lưu thành viên trong một list và tìm bằng vòng lặp: đúng nhưng chậm dần, và có khi tạo hai thẻ cho cùng một số vì thu ngân gõ `0912 345 678` thay vì `0912345678`. Đội kỹ thuật yêu cầu lưu bằng **dict** (Session 13): khóa là số điện thoại **đã chuẩn hóa**, giá trị là số điểm.

Bạn xây dựng module **"WinMart Member Points CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_members()` có 4 thành viên; `normalize_phone` (bỏ khoảng trắng, dấu chấm) có sẵn. Số điện thoại hợp lệ: 10 chữ số, bắt đầu bằng 0.

**Chức năng 1 — Tra điểm.**

**Chức năng 2 — Đăng ký** (0 điểm).

**Chức năng 3 — Tích điểm** theo số tiền hóa đơn (số nguyên từ 1.000; điểm = số tiền chia lấy phần nguyên cho 1.000).

**Chức năng 4 — Đổi điểm** (số nguyên dương, không quá số điểm đang có).

**Chức năng 5 — Hủy thẻ.**

**Chức năng 6 — Thoát** (in số thành viên).

Thông báo lỗi (in sau `Lỗi: `): `Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`, `Không có thành viên <số>`, `Số điện thoại đã là thành viên`, `Số tiền phải là số nguyên từ 1000 trở lên`, `Số điểm đổi phải là số nguyên dương`, `Không đủ điểm (hiện có <điểm>)`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== WINMART - THẺ THÀNH VIÊN =====
1. Tra điểm
2. Đăng ký thành viên
3. Tích điểm theo hóa đơn
4. Đổi điểm
5. Hủy thẻ
6. Thoát
Chọn chức năng (1-6): 1
Số điện thoại: 0912 345 678
Thành viên 0912345678: 120 điểm

[menu chính]
Chọn chức năng (1-6): 1
Số điện thoại: 091234567
Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0

[menu chính]
Chọn chức năng (1-6): 2
Số điện thoại: 0977.888.999
Đã đăng ký 0977888999, điểm: 0

[menu chính]
Chọn chức năng (1-6): 2
Số điện thoại: 0912345678
Lỗi: Số điện thoại đã là thành viên

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Số viết nhiều kiểu.** `0912 345 678`, `0912.345.678` và `0912345678` là một thành viên; đăng ký lại bị từ chối.

**Bẫy 2 — Số sai dạng.** 9 hoặc 11 chữ số, không bắt đầu bằng 0, có chữ cái, chuỗi rỗng.

**Bẫy 3 — Số tiền, số điểm sai.** Dưới 1.000, âm, số thập phân, chữ; đổi 0 điểm; đổi nhiều hơn số đang có. Lỗi không làm đổi điểm.

**Bẫy 4 — Thẻ đã hủy.** Tra, tích điểm, đổi điểm với thẻ vừa hủy đều báo không có thành viên.

**Bẫy 5 — Siêu thị lớn.** 100.000 lần tra trên 200.000 thành viên trong 2 giây; không duyệt cả danh sách thành viên.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Vì sao lưu thành viên bằng dict nhanh hơn list khi tra theo số điện thoại (Big-O mỗi lần tra; ước lượng số phép so sánh cho 100.000 lần tra trên 200.000 thành viên với mỗi cách).
- Vì sao phải chuẩn hóa số điện thoại **trước** khi tra dict; điều gì xảy ra nếu bỏ bước này.

**(2) Triển khai code**

- Viết các hàm trong `the_thanh_vien.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session14_TH01`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-14-thuc-hanh-cli/bai-01 rồi chép các tệp vào kho: `the_thanh_vien.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
