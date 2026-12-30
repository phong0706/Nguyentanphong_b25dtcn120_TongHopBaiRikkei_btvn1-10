# Công cụ đối chiếu lời giải ở kho J&T Express

### 1. Bối cảnh & Vấn đề

![Bản tính khối lượng lớn thứ hai ở kho J&T Express cho kết quả khác bản vét cạn](minh_hoa.png)

*Bản tính khối lượng lớn thứ hai ở kho J&T Express cho kết quả khác bản vét cạn*

Ở kho trung chuyển của **J&T Express**, kiện nặng nhất mỗi lô đi xe nâng; băng chuyền phải chịu được **khối lượng lớn thứ hai** của lô (hai kiện cùng nặng nhất thì lấy chính khối lượng đó). Bản nhanh `second_fast` đã qua mấy lần thử tay, nhưng tuần trước băng chuyền quá tải ở một lô có hai kiện 5 kg.

Cách kiểm chứng: dùng một bản **vét cạn** chắc chắn đúng (`second_brute`), sinh hàng trăm lô ngẫu nhiên **theo hạt giống** để lần chạy nào cũng ra đúng các lô đó, rồi so hai bản trên từng lô.

Bạn xây dựng **"J&T Batch Compare CLI"** và viết lại bản nhanh.

### 2. Yêu cầu nghiệp vụ

`second_brute` và `second_fast` có sẵn, **không sửa**. Lô dưới 2 kiện trả `None`. Các lô sinh ra có từ 0 đến 6 kiện, khối lượng từ 1 đến `max_value` (ban đầu là 3).

- **Chức năng 1 — Chạy thử một lô**: nhập các khối lượng (1 đến 1000, tối đa 30 kiện, để trống là lô rỗng). In `Lô <list>: vét cạn <a> | bản nhanh <b> | bản viết lại <c>`.

- **Chức năng 2, 3 — Đối chiếu** bản nhanh hoặc bản viết lại với bản vét cạn: nhập hạt giống (0 đến 9999) và số lô (1 đến 5000). In `Hạt giống <s>, <r> lô, khối lượng 1 đến <m>: <tên bản> sai <k> lô, lô sai đầu tiên là lô <i>: <list>` hoặc `…: <tên bản> khớp cả <r> lô`. Phần in có sẵn trong `show_compare`; bạn viết `random_case` và `compare`.

- **Chức năng 4 — Đổi khối lượng lớn nhất** (1 đến 1000): in `Các lô sinh ra có khối lượng từ 1 đến <m>`.

- **Chức năng 5 — Thoát**: in `Tạm biệt!`.

`random_case` gọi `rng.randint(0, max_size)` lấy số kiện, rồi `rng.randint(1, max_value)` cho từng kiện; `compare` tạo `random.Random(seed)` một lần cho mọi lô.

Thông báo lỗi (in sau `Lỗi: `): `Khối lượng phải là số nguyên từ 1 đến 1000: <chữ đã nhập>`, `Một lô có tối đa 30 kiện`, `Hạt giống phải là số nguyên từ 0 đến 9999`, `Số lô phải là số nguyên từ 1 đến 5000`, `Khối lượng lớn nhất phải là số nguyên từ 1 đến 1000`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== J&T EXPRESS - ĐỐI CHIẾU LỜI GIẢI =====
1. Chạy thử một lô
2. Đối chiếu bản nhanh với bản vét cạn
3. Đối chiếu bản viết lại với bản vét cạn
4. Đổi khối lượng lớn nhất khi sinh lô
5. Thoát
Chọn chức năng (1-5): 1
Khối lượng các kiện (kg): 5 5 3
Lô [5, 5, 3]: vét cạn 5 | bản nhanh 3 | bản viết lại 5

[menu chính]
Chọn chức năng (1-5): 2
Hạt giống: 7
Số lô: 200
Hạt giống 7, 200 lô, khối lượng 1 đến 3: bản nhanh sai 63 lô, lô sai đầu tiên là lô 9: [3, 1, 3, 3, 2]

[menu chính]
Chọn chức năng (1-5): 3
Hạt giống: 7
Số lô: 200
Hạt giống 7, 200 lô, khối lượng 1 đến 3: bản viết lại khớp cả 200 lô

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Hai kiện cùng nặng nhất.** Lô `5 5 3`: kết quả đúng là 5.

**Bẫy 2 — Tái lập.** Cùng hạt giống, số lô và phạm vi thì kết quả phải giống hệt ở mọi lần chạy: không dùng `random.randint` của module.

**Bẫy 3 — Phạm vi quá rộng.** Đổi khối lượng lớn nhất thành 1000 thì bản nhanh "khớp cả 200 lô" dù vẫn lỗi: giá trị hiếm khi trùng nhau.

**Bẫy 4 — Hàm sửa dữ liệu.** `compare` truyền **bản sao** của lô cho từng hàm; lô báo ra phải là lô gốc.

**Bẫy 5 — Lô rỗng, một kiện, lô lớn.** Dưới 2 kiện trả `None`; `second_new` xử lý 400.000 kiện trong 2 giây, không xếp.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Chạy tay `second_fast` trên lô `5 5 3` (bảng giá trị `first`, `second` sau từng kiện) và chỉ ra dòng mã làm sai.
- Thiết kế `second_new`: giá trị khởi đầu của hai biến, các nhánh so sánh, kiện bằng khối lượng lớn nhất đi vào nhánh nào.
- Vì sao cần hạt giống; vì sao phạm vi giá trị nhỏ (1 đến 3) bắt lỗi tốt hơn phạm vi 1 đến 1000; kết quả đối chiếu của bạn với hai hạt giống tự chọn.

**(2) Triển khai code**

- Viết các hàm trong `doi_chieu_lo.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session24_TH03`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-24-thuc-hanh-cli/bai-03 rồi chép các tệp vào kho: `doi_chieu_lo.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
