# Hệ thống bảng giá khuyến mãi cuối tuần của Co.opmart

### 1. Bối cảnh & Vấn đề

![Nhân viên Co.opmart kiểm tra bảng giá khuyến mãi trên màn hình](minh_hoa.png)

*Nhân viên Co.opmart kiểm tra bảng giá khuyến mãi trên màn hình*

Mỗi cuối tuần, các ngành hàng của siêu thị **Co.opmart** gửi giá khuyến mãi lên hệ thống theo thứ tự ngành hàng. Màn hình ở lối vào phải hiện **giá từ thấp đến cao**, cùng giá thì theo tên để lần xem nào cũng như nhau. Bảng gốc phải giữ thứ tự ngành hàng gửi để bộ phận đối soát dùng.

Bản cũ dùng Selection sort trên chính list gốc: chậm với các đợt khuyến mãi lớn (hàng chục nghìn mã hàng) và làm mất thứ tự gửi. Đội kỹ thuật yêu cầu **tự viết Merge sort** (Session 17): kết quả là **list mới**, cắt tại `len // 2`, kể cả khi chỉ có một sản phẩm cũng phải trả bản sao.

Bạn xây dựng module **"Co.opmart Promo Board CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_items()` có 6 sản phẩm, mỗi sản phẩm là `(tên, giá)`. Tên không phân biệt hoa thường, bỏ khoảng trắng hai đầu. Giá hợp lệ: số nguyên từ 1.000 đến 5.000.000 đồng.

**Chức năng 1 — Xem bảng giá** tăng dần.

**Chức năng 2 — Thêm sản phẩm.**

**Chức năng 3 — Đổi giá** (in `Đã đổi giá <tên>: <cũ> -> <mới>`).

**Chức năng 4 — Xem k sản phẩm rẻ nhất** (k từ 1 đến số sản phẩm).

**Chức năng 5 — Thoát** (in số sản phẩm).

Thông báo lỗi (in sau `Lỗi: `): `Giá phải là số nguyên từ 1000 đến 5000000`, `Tên sản phẩm không được để trống`, `Sản phẩm đã có: <tên>`, `Không có sản phẩm <tên>`, `Số sản phẩm phải từ 1 đến <n>`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== CO.OPMART - KHUYẾN MÃI CUỐI TUẦN =====
1. Xem bảng giá (thấp đến cao)
2. Thêm sản phẩm
3. Đổi giá
4. Xem k sản phẩm rẻ nhất
5. Thoát
Chọn chức năng (1-5): 1
1. Sữa tươi 1L - 32000 đ
2. Bánh quy - 39000 đ
3. Nước mắm 500ml - 39000 đ
4. Dầu ăn 1L - 52000 đ
5. Mì gói thùng - 105000 đ
6. Gạo ST25 5kg - 165000 đ

[menu chính]
Chọn chức năng (1-5): 2
Tên sản phẩm:  Trứng gà 10 quả
Giá (đồng): 29000
Đã thêm Trứng gà 10 quả

[menu chính]
Chọn chức năng (1-5): 2
Tên sản phẩm: bánh quy
Giá (đồng): 30000
Lỗi: Sản phẩm đã có: bánh quy

[menu chính]
Chọn chức năng (1-5): 2
Tên sản phẩm: Muối
Giá (đồng): 500
Lỗi: Giá phải là số nguyên từ 1000 đến 5000000

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Cùng giá.** `Bánh quy` và `Nước mắm 500ml` cùng 39.000 đồng: `Bánh quy` trước; sau khi đổi giá, sản phẩm cùng giá vẫn theo tên.

**Bẫy 2 — Giá sai.** Dưới 1.000, trên 5.000.000, số thập phân, số âm, chữ, chuỗi rỗng; lỗi không làm đổi bảng.

**Bẫy 3 — Một sản phẩm.** `merge_sort_items` với list một phần tử trả list mới chứ không phải chính list truyền vào.

**Bẫy 4 — Không sửa bảng gốc.** Xem bảng giá xong, list gốc vẫn theo thứ tự ngành hàng gửi.

**Bẫy 5 — Đợt khuyến mãi lớn.** Xếp 50.000 sản phẩm trong 3 giây; không dùng `sort()`, `sorted()`; hàm phải tự gọi đệ quy.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Giải thuật Merge sort từng bước (B1 cơ sở, B2 chia, B3, B4 xếp hai nửa, B5 trộn) và lưu đồ; vẽ cây chia và các lần trộn trên 6 sản phẩm mẫu.
- Ba câu hỏi kiểm tra đệ quy của Session 17 áp dụng cho `merge_sort_items`; điều gì xảy ra nếu cơ sở viết `len(items) == 1`.
- Big-O thời gian và bộ nhớ phụ; vì sao 50.000 sản phẩm Merge sort xong nhanh còn Selection sort thì không.

**(2) Triển khai code**

- Viết các hàm trong `khuyen_mai.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session18_TH02`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-18-thuc-hanh-cli/bai-02 rồi chép các tệp vào kho: `khuyen_mai.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
