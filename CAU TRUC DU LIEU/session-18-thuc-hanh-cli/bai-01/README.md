# Hệ thống tra cứu mã sản phẩm trong kho trang sức PNJ

### 1. Bối cảnh & Vấn đề

![Nhân viên kho PNJ tra mã sản phẩm trên máy quét](minh_hoa.png)

*Nhân viên kho PNJ tra mã sản phẩm trên máy quét*

Kho trung tâm của **PNJ** quản lý hàng chục nghìn mã trang sức. Danh sách sản phẩm trên máy quét **luôn xếp tăng dần theo mã** (dạng `PNJ` và 4 chữ số). Mỗi lần nhân viên quét một mã, máy phải trả lời ngay sản phẩm đó có trong kho không, và ở vị trí nào.

Bản đang dùng tra bằng cách duyệt từ đầu danh sách, nên giờ cao điểm máy quét chậm hẳn. Bản sửa thử thì viết tìm kiếm nhị phân với `while lo < hi`, nên **mã đầu và mã cuối bị báo "không có"**. Khi thêm sản phẩm, bản cũ `append` vào cuối rồi quên xếp lại, nên lần tra sau sai. Đội kỹ thuật yêu cầu **tự viết tìm kiếm nhị phân** (Session 19) trên đoạn đóng `[lo, hi]`, in **số lần xét** để đối chiếu, và thêm sản phẩm **vào đúng chỗ** để danh sách luôn xếp.

Bạn xây dựng module **"PNJ Stock Lookup CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_stock()` gồm 7 cặp `(mã, tên)` đã xếp theo mã. Mã không phân biệt hoa thường và không trùng. **Số lần xét** là số lần so mã cần tìm với `items[mid]`.

- **Chức năng 1 — Xem kho**: mỗi dòng `<vị trí>. <mã> | <tên>`, vị trí bắt đầu từ 0.

- **Chức năng 2 — Tra mã sản phẩm**: in `Tìm thấy <mã> | <tên> ở vị trí <i> (<k> lần xét)` hoặc `Không có <mã> (<k> lần xét)`.

- **Chức năng 3 — Thêm sản phẩm**: nhập mã và tên (1 đến 30 ký tự), chèn vào đúng chỗ theo mã, in `Đã thêm <mã> ở vị trí <i>`.

- **Chức năng 4 — Thoát**: in `Kho có <n> sản phẩm. Tạm biệt!`.

Thông báo lỗi (in sau `Lỗi: `): `Mã sản phẩm phải có dạng PNJ và 4 chữ số`, `Mã sản phẩm đã có: <mã>`, `Tên sản phẩm phải có từ 1 đến 30 ký tự`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== PNJ - TRA CỨU KHO TRANG SỨC =====
1. Xem kho
2. Tra mã sản phẩm
3. Thêm sản phẩm
4. Thoát
Chọn chức năng (1-4): 1
0. PNJ1003 | Nhẫn vàng 18K
1. PNJ1008 | Dây chuyền bạc
2. PNJ1012 | Bông tai kim cương
3. PNJ1017 | Lắc tay vàng trắng
4. PNJ1021 | Mặt dây ngọc trai
5. PNJ1026 | Nhẫn cưới 14K
6. PNJ1030 | Vòng tay bạc

[menu chính]
Chọn chức năng (1-4): 2
Mã sản phẩm: PNJ1017
Tìm thấy PNJ1017 | Lắc tay vàng trắng ở vị trí 3 (1 lần xét)

[menu chính]
Chọn chức năng (1-4): 2
Mã sản phẩm: pnj1003
Tìm thấy PNJ1003 | Nhẫn vàng 18K ở vị trí 0 (3 lần xét)

[menu chính]
Chọn chức năng (1-4): 2
Mã sản phẩm: PNJ1020
Không có PNJ1020 (3 lần xét)

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Mã đầu và mã cuối.** `PNJ1003` (vị trí 0) và `PNJ1030` (vị trí 6) đều tìm thấy sau 3 lần xét; vòng lặp phải chạy cả khi đoạn chỉ còn một phần tử.

**Bẫy 2 — Mã không có.** Mã nằm giữa hai mã (`PNJ1020`), nhỏ hơn hoặc lớn hơn mọi mã: báo không có, không lặp mãi, không lỗi chỉ số.

**Bẫy 3 — Kho rỗng.** Tra trên kho rỗng trả không có với 0 lần xét; thêm vào kho rỗng ở vị trí 0.

**Bẫy 4 — Thêm vẫn giữ thứ tự.** Mã nhỏ hơn mọi mã vào vị trí 0, lớn hơn mọi mã vào cuối; mã trùng hoặc tên sai thì không thêm gì.

**Bẫy 5 — Giờ cao điểm.** 20.000 lần tra trên 9.000 mã trong 2 giây, mỗi lần tối đa 14 lần xét; không dùng `bisect`, `in`, `index()`.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Giải thuật tìm kiếm nhị phân từng bước (B1, B2, …) và lưu đồ; chạy tay `lo`, `hi`, `mid` khi tra `PNJ1003`, `PNJ1030` và `PNJ1020`.
- Giải thích vì sao điều kiện phải là `lo <= hi` (thử `lo < hi` với mã đầu) và vì sao vòng lặp luôn dừng.
- Số lần xét nhiều nhất với n mã; Big-O của tra cứu và của thêm sản phẩm (tìm vị trí và chèn).

**(2) Triển khai code**

- Viết các hàm trong `kho_trang_suc.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session20_TH01`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-20-thuc-hanh-cli/bai-01 rồi chép các tệp vào kho: `kho_trang_suc.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
