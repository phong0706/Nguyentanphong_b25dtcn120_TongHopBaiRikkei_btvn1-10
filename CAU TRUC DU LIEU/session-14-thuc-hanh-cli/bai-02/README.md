# Hệ thống thống kê món bán trong ca của Phúc Long

### 1. Bối cảnh & Vấn đề

![Nhân viên quầy Phúc Long ghi món bán và xem thống kê cuối ca](minh_hoa.png)

*Nhân viên quầy Phúc Long ghi món bán và xem thống kê cuối ca*

Quầy **Phúc Long** ghi từng lần bán (mã món, số ly) trong ca. Cuối ca, quản lý xem **số ly của từng món**, **doanh thu**, và **món bán chạy nhất** để chuẩn bị nguyên liệu cho ca sau. Mỗi ca ở cửa hàng đông có hàng nghìn lần bán.

Bản cũ lưu mỗi lần bán thành một dòng trong list rồi cuối ca đếm lại bằng vòng lặp lồng nhau: chậm, và mã món gõ chữ thường (`td02`) bị đếm thành món khác. Đội kỹ thuật yêu cầu đếm ngay khi bán bằng **dict** (Session 13, mẫu đếm tần suất): khóa là mã món (chữ in hoa), giá trị là tổng số ly.

Bạn xây dựng module **"Phúc Long Shift Sales CLI"**.

### 2. Yêu cầu nghiệp vụ

Thực đơn `make_menu()` có sẵn: mã món -> (tên, giá). Dict đếm `sales` bắt đầu rỗng mỗi ca.

**Chức năng 1 — Xem thực đơn.**

**Chức năng 2 — Bán món**: mã món (không phân biệt hoa thường), số ly từ 1 đến 20.

**Chức năng 3 — Thống kê ca**: mỗi món đã bán một dòng theo thứ tự thực đơn, rồi dòng tổng doanh thu.

**Chức năng 4 — Món bán chạy nhất**: nhiều món bằng nhau thì liệt kê hết.

**Chức năng 5 — Thoát.**

Thông báo lỗi: `Không có món <MÃ>`, `Số ly phải từ 1 đến 20`, `Ca này chưa bán món nào`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== PHÚC LONG - QUẦY BÁN =====
1. Xem thực đơn
2. Bán món
3. Thống kê ca
4. Món bán chạy nhất
5. Thoát
Chọn chức năng (1-5): 1
TS01 | Trà sữa Phúc Long | 55.000đ
TD02 | Trà đào | 50.000đ
CF03 | Cà phê sữa | 45.000đ
TV04 | Trà vải | 50.000đ
MT05 | Matcha đá xay | 65.000đ

[menu chính]
Chọn chức năng (1-5): 4
Lỗi: Ca này chưa bán món nào

[menu chính]
Chọn chức năng (1-5): 2
Mã món: td02
Số ly: 3
Đã bán Trà đào. Trong ca: 3 ly

[menu chính]
Chọn chức năng (1-5): 2
Mã món: XX99
Số ly: 1
Lỗi: Không có món XX99

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Mã chữ thường, có khoảng trắng.** ` td02 ` là `TD02`.

**Bẫy 2 — Số ly sai.** 0, 21, âm, số thập phân, chữ, rỗng; lỗi không làm đổi số liệu.

**Bẫy 3 — Ca chưa bán.** Thống kê chỉ có dòng `Tổng doanh thu: 0đ`; món bán chạy nhất báo lỗi.

**Bẫy 4 — Nhiều món bằng nhau.** Liệt kê tất cả, theo thứ tự thực đơn.

**Bẫy 5 — Ca đông.** 100.000 lần bán trong 2 giây; không duyệt thực đơn hay danh sách bán khi ghi một lần bán.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Chạy tay dict `sales` sau mỗi lần bán của màn hình mẫu.
- So sánh cách cũ (list các lần bán, cuối ca đếm lại) với cách đếm ngay bằng dict: Big-O mỗi lần bán và cả ca thống kê.

**(2) Triển khai code**

- Viết các hàm trong `ban_hang.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session14_TH02`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-14-thuc-hanh-cli/bai-02 rồi chép các tệp vào kho: `ban_hang.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
