# Hệ thống quản lý lô thuốc theo hạn dùng của Pharmacity

### 1. Bối cảnh & Vấn đề

![Dược sĩ Pharmacity tìm lô thuốc sắp hết hạn để bán trước](minh_hoa.png)

*Dược sĩ Pharmacity tìm lô thuốc sắp hết hạn để bán trước*

Ở nhà thuốc **Pharmacity**, mỗi loại thuốc về theo **lô**, mỗi lô có hạn dùng riêng. Quy định là **hết hạn trước, xuất trước**: lô có hạn dùng sớm nhất phải được bán trước, và cuối tháng dược sĩ phải tìm các lô đã hết hạn để hủy. Lô nhập vào cuối danh sách theo thứ tự xe hàng về, nên danh sách thường **gần như đã theo hạn dùng**, chỉ vài lô lệch.

Bản thử nghiệm tìm lô bán trước bằng cách so ngày dạng `15/03/2027` như chuỗi, nên `01/12/2026` bị coi là trước `15/03/2026`. Đội kỹ thuật chốt định dạng `YYYY-MM-DD` và yêu cầu **Insertion sort** (Session 15) trên bản chép, vì danh sách gần như đã xếp.

Bạn xây dựng module **"Pharmacity Expiry CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_lots()` có 4 lô `[mã lô, tên thuốc, hạn dùng]`. Mã lô viết hoa, bỏ khoảng trắng; ngày hợp lệ: dạng `YYYY-MM-DD`, năm 2020 đến 2040, tháng 01–12, ngày 01–31.

**Chức năng 1 — Xem lô theo hạn dùng** (sớm trước; cùng hạn theo mã).

**Chức năng 2 — Nhập lô mới.**

**Chức năng 3 — Xuất lô hết hạn trước** (lấy lô ra khỏi kho).

**Chức năng 4 — Lô đã hết hạn** tính đến một ngày (hạn dùng **trước** ngày đó).

**Chức năng 5 — Thoát.**

Thông báo (lỗi in sau `Lỗi: `): `Ngày phải có dạng YYYY-MM-DD hợp lệ`, `Mã lô không được để trống`, `Mã lô đã có: <mã>`, `Tên thuốc không được để trống`, `Kho trống`; không có lô hết hạn thì in `Không có lô hết hạn`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== PHARMACITY - LÔ THUỐC THEO HẠN DÙNG =====
1. Xem lô theo hạn dùng
2. Nhập lô mới
3. Xuất lô hết hạn trước
4. Lô đã hết hạn tính đến ngày
5. Thoát
Chọn chức năng (1-5): 1
L04 | Siro ho | 2026-08-05
L02 | Vitamin C | 2026-11-30
L03 | Oresol | 2027-01-10
L01 | Paracetamol 500mg | 2027-03-15

[menu chính]
Chọn chức năng (1-5): 2
Mã lô: l05
Tên thuốc: Men tiêu hóa
Hạn dùng (YYYY-MM-DD): 2026-09-01
Đã nhập lô L05

[menu chính]
Chọn chức năng (1-5): 2
Mã lô: L02
Tên thuốc: Vitamin C
Hạn dùng (YYYY-MM-DD): 2027-05-01
Lỗi: Mã lô đã có: L02

[menu chính]
Chọn chức năng (1-5): 2
Mã lô: L06
Tên thuốc: Băng cá nhân
Hạn dùng (YYYY-MM-DD): 2027-13-01
Lỗi: Ngày phải có dạng YYYY-MM-DD hợp lệ

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Ngày sai dạng.** `2027-1-10`, `10/01/2027`, tháng 13, ngày 32, năm 2019, chữ, chuỗi rỗng.

**Bẫy 2 — Mã lô trùng, viết thường.** `l02` trùng `L02`; lỗi không làm đổi kho.

**Bẫy 3 — Cùng hạn dùng.** Hai lô cùng ngày: mã nhỏ hơn đứng trước và được xuất trước.

**Bẫy 4 — Kho trống, ranh giới ngày.** Xuất khi kho trống; lô hết hạn đúng ngày kiểm tra **chưa** tính là hết hạn.

**Bẫy 5 — Kho lớn gần xếp xong.** 3.001 lô (3.000 lô đã theo hạn, thêm một lô lệch) xếp xong trong 1 giây; không dùng `sort()`, `sorted()`.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Vì sao chuỗi `YYYY-MM-DD` so sánh như chuỗi cũng đúng thứ tự ngày, còn `DD/MM/YYYY` thì không? Cho một ví dụ.
- Giải thuật Insertion sort từng bước và lưu đồ; số phép so sánh khi danh sách đã xếp, khi gần xếp xong (Bẫy 5), khi xếp ngược.

**(2) Triển khai code**

- Viết các hàm trong `han_dung.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 5 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session16_TH02`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-16-thuc-hanh-cli/bai-02 rồi chép các tệp vào kho: `han_dung.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
