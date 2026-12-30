# Hệ thống nhập lô mã đơn giao hàng của Ahamove

### 1. Bối cảnh & Vấn đề

![Nhân viên Ahamove dán một lô mã đơn từ tệp của chủ shop](minh_hoa.png)

*Nhân viên Ahamove dán một lô mã đơn từ tệp của chủ shop*

Chủ shop gửi cho **Ahamove** một lô mã đơn chép từ bảng tính; nhân viên dán cả lô vào chương trình nhập. Lô thường có mã **bị dán lặp**, mã viết thường, thừa khoảng trắng, và có cả mã đã nhập từ hôm trước. Nhập trùng một mã nghĩa là tài xế đi lấy hàng hai lần.

Bản cũ so **từng mã với mọi mã đứng trước** và tra mã trong **list**. Lô vài chục mã thì ổn; lô 200.000 mã của sàn thương mại điện tử thì chạy cả buổi. Yêu cầu mới: dùng **bảng băm** (Session 21, Lesson 03): duyệt lô **một lượt**, ghi nhớ mã đã gặp bằng từ điển hoặc tập hợp, tra trước rồi mới ghi.

Bạn xây dựng **"Ahamove Batch Import CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_stock()` gồm 5 mã đã có trong hệ thống. Mã đúng có dạng `AH` và 6 chữ số; `normalize` (có sẵn) bỏ khoảng trắng, viết hoa và báo lỗi mã sai. Vị trí tính **từ 1**.

- **Chức năng 1 — Xem các mã đã nhập**: `<stt>. <mã>`, cuối cùng `Có <n> mã`.

- **Chức năng 2 — Kiểm tra lô** (các mã cách nhau bởi dấu phẩy, không nhập vào hệ thống): in `Lô <n> mã: không có mã lặp` hoặc `Lô <n> mã: mã thứ <j> lặp lại mã thứ <i> (<mã>)` cho **lần lặp gặp đầu tiên**.

- **Chức năng 3 — Nhập lô**: mã chưa có được thêm vào cuối; in `Đã nhập <a> mã, bỏ <b> mã trùng`, có mã bị bỏ thì in thêm `Mã bị bỏ: <các mã, cách nhau bởi dấu phẩy và dấu cách>`.

- **Chức năng 4 — Tra một mã**: in `Mã <mã> ở vị trí <i>` hoặc `Chưa có mã <mã>`.

- **Chức năng 5 — Thoát**: in `Hệ thống có <n> mã. Tạm biệt!`.

Thông báo lỗi (in sau `Lỗi: `): `Mã đơn không hợp lệ: <chuỗi đã nhập>`, `Lô không có mã nào`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== AHAMOVE - NHẬP LÔ MÃ ĐƠN =====
1. Xem các mã đã nhập
2. Kiểm tra lô
3. Nhập lô
4. Tra một mã
5. Thoát
Chọn chức năng (1-5): 1
1. AH000101
2. AH000102
3. AH000105
4. AH000109
5. AH000112
Có 5 mã

[menu chính]
Chọn chức năng (1-5): 2
Các mã (cách nhau bởi dấu phẩy): AH000201, AH000202, ah000201
Lô 3 mã: mã thứ 3 lặp lại mã thứ 1 (AH000201)

[menu chính]
Chọn chức năng (1-5): 2
Các mã (cách nhau bởi dấu phẩy): AH000301,AH000302
Lô 2 mã: không có mã lặp

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Viết khác kiểu vẫn là một mã.** `ah000201` và `AH000201 ` là một mã; phải chuẩn hóa trước khi so.

**Bẫy 2 — Lần lặp đầu tiên.** Với lô `201, 202, 203, 202, 201` kết quả là mã thứ 4 lặp mã thứ 2, không phải mã thứ 5 lặp mã thứ 1.

**Bẫy 3 — Trùng trong lô và trùng với hệ thống.** Khi nhập, mã lặp trong chính lô chỉ được thêm một lần; mã đã có từ trước bị bỏ; list mã bị bỏ theo đúng thứ tự gặp.

**Bẫy 4 — Lô sai.** Lô rỗng hoặc có một mã sai dạng: báo lỗi và **không nhập mã nào** của lô.

**Bẫy 5 — Lô lớn.** 200.000 mã trong 2 giây; tra một mã không duyệt list.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Các bước của `first_duplicate` (B1, B2, …) và lưu đồ; bảng chạy tay với lô `201, 202, 203, 202, 201`.
- Vì sao chương trình giữ song song list `stock`, tập `known` và từ điển `positions`; mỗi cấu trúc trả lời câu hỏi nào và phải cập nhật khi nào.
- Số phép so của bản cũ với lô 200.000 mã không lặp; Big-O của kiểm tra lô, nhập lô, tra một mã theo cách cũ và cách mới.

**(2) Triển khai code**

- Viết các hàm trong `nhap_lo.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session22_TH04`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-22-thuc-hanh-cli/bai-04 rồi chép các tệp vào kho: `nhap_lo.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
