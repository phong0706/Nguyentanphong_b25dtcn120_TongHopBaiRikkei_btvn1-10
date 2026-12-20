# Hệ thống kiểm tra tài khoản cảnh báo lừa đảo của VietinBank

### 1. Bối cảnh & Vấn đề

![Giao dịch viên VietinBank kiểm tra tài khoản nhận tiền trước khi chuyển](minh_hoa.png)

*Giao dịch viên VietinBank kiểm tra tài khoản nhận tiền trước khi chuyển*

Trước mỗi lệnh chuyển tiền trên ứng dụng **VietinBank iPay**, hệ thống kiểm tra **tài khoản nhận** có nằm trong **danh sách cảnh báo** (tài khoản bị báo cáo lừa đảo) hay không. Danh sách có hàng trăm nghìn số và được tra hàng triệu lần mỗi ngày, nên mỗi lần tra phải gần như tức thì.

Bản cũ giữ danh sách cảnh báo trong một list và dùng `in` trên list. Nhóm kỹ thuật muốn đổi sang **set** (Session 13) và cần **số đo thật** để thuyết phục ban quản lý: viết thêm chức năng đo thời gian tra trên list và trên set bằng `timeit` khi danh sách lớn gấp đôi.

Bạn xây dựng module **"VietinBank Account Watchlist CLI"**.

### 2. Yêu cầu nghiệp vụ

Danh sách mẫu `make_blacklist()` và `money` có sẵn. Số tài khoản: bỏ dấu cách, dấu gạch; hợp lệ khi gồm 9 đến 14 chữ số.

**Chức năng 1 — Kiểm tra giao dịch**: tài khoản nhận, số tiền (số nguyên từ 10.000).

**Chức năng 2 — Thêm tài khoản cảnh báo.**

**Chức năng 3 — Kiểm tra một lô** (các số cách nhau dấu phẩy; in số bị chặn trên tổng, và các số bị chặn theo thứ tự nhập).

**Chức năng 4 — Đo**: n = 10.000, 20.000, 40.000 tài khoản, mỗi cách tra 2.000 số.

**Chức năng 5 — Thoát.**

Thông báo: `CHẶN: tài khoản <số> nằm trong danh sách cảnh báo`, `Cho phép chuyển <tiền>đ tới <số>`; lỗi `Số tài khoản phải gồm 9 đến 14 chữ số`, `Số tiền phải là số nguyên từ 10000 trở lên`, `Tài khoản đã có trong danh sách cảnh báo`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== VIETINBANK - CẢNH BÁO TÀI KHOẢN =====
1. Kiểm tra giao dịch
2. Thêm tài khoản cảnh báo
3. Kiểm tra một lô tài khoản
4. Đo tra cứu list và set
5. Thoát
Chọn chức năng (1-5): 1
Tài khoản nhận: 1903 5566 7788
Số tiền: 500000
CHẶN: tài khoản 190355667788 nằm trong danh sách cảnh báo

[menu chính]
Chọn chức năng (1-5): 1
Tài khoản nhận: 0071000123457
Số tiền: 2000000
Cho phép chuyển 2.000.000đ tới 0071000123457

[menu chính]
Chọn chức năng (1-5): 1
Tài khoản nhận: 0071000123457
Số tiền: 5000
Lỗi: Số tiền phải là số nguyên từ 10000 trở lên

[menu chính]
Chọn chức năng (1-5): 1
Tài khoản nhận: 1903-5566
Số tiền: 100000
Lỗi: Số tài khoản phải gồm 9 đến 14 chữ số

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 4 in dạng sau (máy soạn đề, Python 3.13):

```plaintext
n | list (ms) | set (ms)
10000 | 170.2 | 0.22
20000 | 310.7 | 0.28
40000 | 664.5 | 0.24
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Số viết nhiều kiểu.** `1903 5566 7788`, `1903-5566-7788` là một tài khoản.

**Bẫy 2 — Số tài khoản, số tiền sai.** Ít hơn 9 hoặc nhiều hơn 14 chữ số, có chữ cái, rỗng; số tiền dưới 10.000, âm, số thập phân.

**Bẫy 3 — Thêm trùng.** Thêm lại số đã có (viết khác kiểu) bị từ chối.

**Bẫy 4 — Đo đúng phần cần so.** Dữ liệu dựng ngoài phần tính giờ; chỉ đo các lần `in`.

**Bẫy 5 — Lô lớn.** Lô 100.000 số trên danh sách 200.000 số trong 2 giây.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Big-O của `in` trên list và trên set; tổng chi phí tra q số trên danh sách n số cho mỗi cách.
- Bảng số đo chức năng 4 trên máy bạn: khi n gấp đôi, thời gian mỗi cách tăng khoảng mấy lần? Kết luận gửi ban quản lý.

**(2) Triển khai code**

- Viết các hàm trong `danh_sach_den.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 5 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session14_TH05`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-14-thuc-hanh-cli/bai-05 rồi chép các tệp vào kho: `danh_sach_den.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
