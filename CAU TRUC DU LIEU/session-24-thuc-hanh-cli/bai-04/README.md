# Công cụ thu nhỏ bộ dữ liệu sai ở Điện Máy Xanh

### 1. Bối cảnh & Vấn đề

![Một bộ doanh số dài làm báo cáo ngày đỉnh của Điện Máy Xanh đếm sai](minh_hoa.png)

*Một bộ doanh số dài làm báo cáo ngày đỉnh của Điện Máy Xanh đếm sai*

Báo cáo tuần của **Điện Máy Xanh** đếm số **ngày đỉnh**: ngày có doanh số lớn hơn hẳn cả ngày liền trước và ngày liền sau. Bản đang chạy `peaks_fast` lệch với bản đối chứng `peaks_brute` ở vài cửa hàng. Các bộ gửi về dài 6, 7 ngày, có khi 30 ngày: nhìn vào không thấy ngay ngày nào gây lỗi.

Anh Hùng yêu cầu **thu nhỏ** bộ sai trước khi sửa: bỏ dần từng ngày, miễn là bộ còn lại vẫn làm hai bản khác nhau. Bộ nhỏ nhất chỉ còn vài ngày và chỉ thẳng vào nguyên nhân.

Bạn xây dựng **"DMX Shrink CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_log()` gồm 5 bộ doanh số (triệu đồng). `peaks_brute`, `peaks_fast` có sẵn, **không sửa**. Một bộ là **sai** khi hai bản cho kết quả khác nhau.

Quy tắc của `shrink(case, fails)`: thử bỏ từng vị trí **từ trái sang phải**; bộ sau khi bỏ vẫn sai thì nhận bộ đó và **quay lại vị trí đầu**; dừng khi đi hết một lượt mà không bỏ được ngày nào. Số lần thử là số bộ đã đưa cho `fails`.

- **Chức năng 1 — Xem nhật ký**: mỗi bộ `<k>. <list> | bản đang chạy <a> | bản đối chứng <b> | KHỚP` (hoặc `SAI`), cuối cùng `Có <n> bộ trong nhật ký`.

- **Chức năng 2 — Tìm bộ sai đầu tiên**: in `Bộ sai đầu tiên: bộ <k>, <list>` hoặc `Không có bộ nào sai`.

- **Chức năng 3, 4 — Thu nhỏ** một bộ trong nhật ký (theo số thứ tự) hoặc bộ tự nhập (doanh số 0 đến 9999, tối đa 40 ngày). In hai dòng: `Bộ <list> (<n> ngày) thu nhỏ còn <list> (<m> ngày) sau <t> lần thử` và `Với bộ nhỏ nhất: bản đang chạy cho <a>, bản đối chứng cho <b>`.

- **Chức năng 5 — Thoát**: in `Tạm biệt!`.

Thông báo lỗi (in sau `Lỗi: `): `Bộ dữ liệu không làm bản đang chạy sai`, `Doanh số phải là số nguyên từ 0 đến 9999: <chữ đã nhập>`, `Một bộ có tối đa 40 ngày`, `Số thứ tự phải từ 1 đến <n>`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== ĐIỆN MÁY XANH - THU NHỎ BỘ DỮ LIỆU SAI =====
1. Xem nhật ký
2. Tìm bộ sai đầu tiên
3. Thu nhỏ một bộ trong nhật ký
4. Thu nhỏ bộ tự nhập
5. Thoát
Chọn chức năng (1-5): 1
1. [12, 30, 18] | bản đang chạy 1 | bản đối chứng 1 | KHỚP
2. [20, 35, 35, 28, 40, 22] | bản đang chạy 2 | bản đối chứng 1 | SAI
3. [15, 15, 15] | bản đang chạy 0 | bản đối chứng 0 | KHỚP
4. [50, 42, 42, 60, 60, 31, 44] | bản đang chạy 1 | bản đối chứng 0 | SAI
5. [] | bản đang chạy 0 | bản đối chứng 0 | KHỚP
Có 5 bộ trong nhật ký

[menu chính]
Chọn chức năng (1-5): 2
Bộ sai đầu tiên: bộ 2, [20, 35, 35, 28, 40, 22]

[menu chính]
Chọn chức năng (1-5): 3
Số thứ tự bộ: 2
Bộ [20, 35, 35, 28, 40, 22] (6 ngày) thu nhỏ còn [35, 35, 22] (3 ngày) sau 11 lần thử
Với bộ nhỏ nhất: bản đang chạy cho 1, bản đối chứng cho 0

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Bộ không sai.** Bộ 1 và bộ rỗng không làm hai bản khác nhau: báo lỗi, không thu nhỏ.

**Bẫy 2 — Bộ đã nhỏ nhất.** `5 5 2` vẫn phải thử bỏ từng ngày (3 lần thử) rồi giữ nguyên.

**Bẫy 3 — Giữ thứ tự, không sửa bộ gốc.** Các ngày còn lại giữ thứ tự cũ; nhật ký không đổi sau khi thu nhỏ.

**Bẫy 4 — Hàm sửa dữ liệu.** `is_failing` truyền bản sao của bộ cho từng hàm.

**Bẫy 5 — Bộ dài.** Bộ 400 ngày phải thu nhỏ xong trong 3 giây.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Bảng chạy tay `shrink` trên bộ 2: mỗi dòng là vị trí thử bỏ, bộ sau khi bỏ, kết quả hai bản, nhận hay không.
- Đọc bộ nhỏ nhất và nêu nguyên nhân lỗi của `peaks_fast` bằng một câu; chỉ ra dòng mã liên quan.
- Số lần thử nhiều nhất của `shrink` với bộ n ngày và Big-O tương ứng.

**(2) Triển khai code**

- Viết các hàm trong `thu_nho.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session24_TH04`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-24-thuc-hanh-cli/bai-04 rồi chép các tệp vào kho: `thu_nho.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
