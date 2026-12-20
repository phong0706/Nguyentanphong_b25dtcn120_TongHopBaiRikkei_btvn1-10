# Hệ thống gom đơn thuốc theo khách của Nhà thuốc An Khang

### 1. Bối cảnh & Vấn đề

![Dược sĩ An Khang tra các đơn thuốc cũ của khách theo số điện thoại](minh_hoa.png)

*Dược sĩ An Khang tra các đơn thuốc cũ của khách theo số điện thoại*

Dược sĩ **Nhà thuốc An Khang** thường cần xem **các đơn thuốc cũ của khách** (theo số điện thoại) để tư vấn: khách hay mua thuốc gì, có đơn nào trùng không. Mỗi đơn có mã `DTxxxx` tăng dần, số điện thoại khách và các dòng thuốc dạng `MÃ xSỐ LƯỢNG`, ví dụ `PARA x2, VITC x1`.

Bản cũ lưu đơn trong một list và mỗi lần tra phải duyệt hết các đơn của cả chuỗi nhà thuốc. Đội kỹ thuật yêu cầu **gom đơn theo khách** bằng dict (Session 13: dict của list, `setdefault`) để tra đơn của một khách không phải duyệt toàn bộ đơn, và dùng set để phát hiện thuốc lặp trong một đơn.

Bạn xây dựng module **"An Khang Prescription CLI"**.

### 2. Yêu cầu nghiệp vụ

Sổ mẫu `make_book()` có sẵn: 3 đơn `DT0001` đến `DT0003` của hai khách.

**Chức năng 1 — Tạo đơn.** Số điện thoại 10 chữ số, bắt đầu bằng 0 (bỏ khoảng trắng); dòng thuốc cách nhau dấu phẩy; mã thuốc 2 đến 8 chữ cái hoặc chữ số (không phân biệt hoa thường), số lượng 1 đến 10; một thuốc không được lặp trong đơn. Đơn lỗi không được lấy mã đơn.

**Chức năng 2 — Tra cứu theo khách** (menu phụ): `1` danh sách mã đơn theo thứ tự tạo; `2` thuốc khách mua nhiều nhất (cộng số lượng qua mọi đơn; bằng nhau lấy thuốc xuất hiện trước).

**Chức năng 3 — Hủy đơn.**

**Chức năng 4 — Thoát.**

Thông báo lỗi: `Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`, `Dòng thuốc sai dạng: <phần sai>`, `Thuốc lặp trong đơn: <MÃ>`, `Khách <số> chưa có đơn`, `Không có đơn <MÃ>`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== AN KHANG - ĐƠN THUỐC =====
1. Tạo đơn
2. Tra cứu theo khách
3. Hủy đơn
4. Thoát
Chọn chức năng (1-4): 2
Số điện thoại: 0912345678
1. Danh sách đơn  2. Thuốc mua nhiều nhất
Chọn: 1
Các đơn: DT0001, DT0003

[menu chính]
Chọn chức năng (1-4): 2
Số điện thoại: 0912345678
1. Danh sách đơn  2. Thuốc mua nhiều nhất
Chọn: 2
Mua nhiều nhất: VITC (4)

[menu chính]
Chọn chức năng (1-4): 1
Số điện thoại: 0987654321
Thuốc: PARA x1, VITC x2, para x3
Lỗi: Thuốc lặp trong đơn: PARA

[menu chính]
Chọn chức năng (1-4): 1
Số điện thoại: 0987654321
Thuốc: AMOX 2
Lỗi: Dòng thuốc sai dạng: AMOX 2

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Thuốc lặp viết khác kiểu.** `PARA x1, VITC x2, para x3` bị từ chối.

**Bẫy 2 — Dòng thuốc sai dạng.** Thiếu `x`, số lượng 0 hoặc 11, mã quá ngắn, có ký tự lạ, dòng rỗng giữa hai dấu phẩy.

**Bẫy 3 — Mã đơn liên tục.** Đơn lỗi không làm mã đơn nhảy; đơn kế tiếp vẫn là số liền sau.

**Bẫy 4 — Hủy hết đơn của khách.** Tra cứu khách đó báo chưa có đơn; hủy lại đơn đã hủy báo không có đơn.

**Bẫy 5 — Chuỗi nhà thuốc.** 30.000 đơn của 3.000 khách và 3.000 lần tra trong 3 giây; tra đơn của khách không duyệt toàn bộ đơn.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Vẽ hai dict (đơn theo mã, mã đơn theo khách) sau từng thao tác của màn hình mẫu.
- Vì sao tạo mã đơn **sau** khi đã kiểm tra xong dữ liệu; Big-O của tra đơn theo khách so với duyệt list toàn bộ đơn.

**(2) Triển khai code**

- Viết các hàm trong `don_thuoc.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 5 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session14_TH03`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-14-thuc-hanh-cli/bai-03 rồi chép các tệp vào kho: `don_thuoc.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
