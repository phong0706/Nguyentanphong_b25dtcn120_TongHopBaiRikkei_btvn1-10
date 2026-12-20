# Hệ thống bộ lọc "Sắp xếp theo" nhiều tiêu chí của Tiki

### 1. Bối cảnh & Vấn đề

![Khách hàng Tiki chọn nhiều tiêu chí sắp xếp kết quả tìm kiếm](minh_hoa.png)

*Khách hàng Tiki chọn nhiều tiêu chí sắp xếp kết quả tìm kiếm*

Trang tìm kiếm của **Tiki** cho khách chọn **nhiều tiêu chí sắp xếp** theo thứ tự ưu tiên, ví dụ "giá tăng, đánh giá giảm": giá là tiêu chí chính, cùng giá thì đánh giá cao trước, vẫn bằng nhau thì giữ **thứ tự đăng bán**. Số tổ hợp tiêu chí rất nhiều nên không thể viết sẵn một khóa cho từng tổ hợp.

Bản thử nghiệm xếp theo tiêu chí chính trước rồi tới tiêu chí phụ, nên kết quả cuối chỉ đúng theo tiêu chí phụ. Đội kỹ thuật yêu cầu xếp **nhiều lượt bằng `sorted`, từ tiêu chí phụ nhất tới tiêu chí chính** (Session 17), dựa vào tính **ổn định** của `sorted`; chuỗi tiêu chí khách gõ phải được kiểm tra kỹ.

Bạn xây dựng module **"Tiki Sort Filter CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_products()` có 6 sản phẩm `[mã, tên, giá (nghìn đồng), đánh giá, đã bán]`. Các tiêu chí hợp lệ: `giá tăng`, `giá giảm`, `đánh giá giảm`, `đã bán giảm`, `tên tăng`.

**Chức năng 1 — Xem sản phẩm** theo thứ tự đăng bán.

**Chức năng 2 — Sắp xếp theo tiêu chí**: khách gõ các tiêu chí cách nhau bằng dấu phẩy (không phân biệt hoa thường, bỏ khoảng trắng thừa, bỏ phần rỗng); in `Sắp xếp theo: <tc1> > <tc2>` rồi danh sách.

**Chức năng 3 — Đăng bán sản phẩm** (mã tự sinh `TK07`, `TK08`, …).

**Chức năng 4 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `): `Tiêu chí không hợp lệ: <tc>`, `Tiêu chí bị lặp: <tc>`, `Tiêu chí mâu thuẫn: <tc>` (hai chiều của cùng một trường), `Cần ít nhất một tiêu chí` (kiểm tra theo thứ tự xuất hiện trong chuỗi); `Tên sản phẩm không được để trống`, `Giá phải là số nguyên từ 1 đến 100000 (nghìn đồng)`, `Đánh giá phải có dạng X.Y từ 1.0 đến 5.0`, `Số đã bán phải là số nguyên không âm`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== TIKI - SẮP XẾP KẾT QUẢ TÌM KIẾM =====
1. Xem sản phẩm (thứ tự đăng bán)
2. Sắp xếp theo tiêu chí
3. Đăng bán sản phẩm
4. Thoát
Chọn chức năng (1-4): 1
1. TK01 | Tai nghe Sony | 890k | 4.8 sao | 1200 đã bán
2. TK02 | Sạc dự phòng Anker | 590k | 4.8 sao | 3500 đã bán
3. TK03 | Bình giữ nhiệt Lock&Lock | 350k | 4.6 sao | 3500 đã bán
4. TK04 | Chuột Logitech | 590k | 4.7 sao | 2100 đã bán
5. TK05 | Bàn phím Akko | 1290k | 4.8 sao | 900 đã bán
6. TK06 | Đèn bàn Xiaomi | 350k | 4.6 sao | 1500 đã bán

[menu chính]
Chọn chức năng (1-4): 2
Tiêu chí: giá tăng, giá giảm, đánh giá giảm, đã bán giảm, tên tăng
Nhập tiêu chí, cách nhau bằng dấu phẩy: Giá tăng, đánh giá giảm
Sắp xếp theo: giá tăng > đánh giá giảm
1. TK03 | Bình giữ nhiệt Lock&Lock | 350k | 4.6 sao | 3500 đã bán
2. TK06 | Đèn bàn Xiaomi | 350k | 4.6 sao | 1500 đã bán
3. TK02 | Sạc dự phòng Anker | 590k | 4.8 sao | 3500 đã bán
4. TK04 | Chuột Logitech | 590k | 4.7 sao | 2100 đã bán
5. TK01 | Tai nghe Sony | 890k | 4.8 sao | 1200 đã bán
6. TK05 | Bàn phím Akko | 1290k | 4.8 sao | 900 đã bán

[menu chính]
Chọn chức năng (1-4): 2
Tiêu chí: giá tăng, giá giảm, đánh giá giảm, đã bán giảm, tên tăng
Nhập tiêu chí, cách nhau bằng dấu phẩy: giá tăng, giá giảm
Lỗi: Tiêu chí mâu thuẫn: giá giảm

[menu chính]
Chọn chức năng (1-4): 2
Tiêu chí: giá tăng, giá giảm, đánh giá giảm, đã bán giảm, tên tăng
Nhập tiêu chí, cách nhau bằng dấu phẩy: rẻ nhất
Lỗi: Tiêu chí không hợp lệ: rẻ nhất

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Thứ tự các lượt xếp.** "giá tăng, đánh giá giảm" cho `TK03, TK06, TK02, TK04, TK01, TK05`; xếp giá trước rồi đánh giá sau sẽ sai.

**Bẫy 2 — Bằng nhau ở mọi tiêu chí.** `TK03` và `TK06` cùng giá, cùng đánh giá: giữ thứ tự đăng bán.

**Bẫy 3 — Chuỗi tiêu chí xấu.** Viết hoa, thừa khoảng trắng, dấu phẩy thừa; tiêu chí lạ, lặp, mâu thuẫn; chuỗi chỉ có dấu phẩy.

**Bẫy 4 — Không sửa danh sách gốc.** Sau khi xếp, chức năng 1 vẫn theo thứ tự đăng bán.

**Bẫy 5 — Kết quả lớn.** 20.000 sản phẩm, 3 tiêu chí, xếp trong 2 giây; không dùng `list.sort()`.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Giải thích vì sao xếp nhiều lượt phải đi từ tiêu chí phụ nhất tới tiêu chí chính, bằng tính ổn định; chạy tay "giá tăng, đánh giá giảm" trên 6 sản phẩm (list sau từng lượt).
- So với một lần `sorted` có khóa tuple: khi nào viết được khóa tuple, vì sao bộ lọc này chọn nhiều lượt; Big-O với c tiêu chí.
- Lưu đồ của `parse_criteria` đúng thứ tự kiểm tra lỗi.

**(2) Triển khai code**

- Viết các hàm trong `bo_loc.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session18_TH05`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-18-thuc-hanh-cli/bai-05 rồi chép các tệp vào kho: `bo_loc.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
