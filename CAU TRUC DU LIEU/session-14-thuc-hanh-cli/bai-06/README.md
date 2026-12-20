# Hệ thống gộp giỏ hàng trùng sản phẩm của Hasaki

### 1. Bối cảnh & Vấn đề

![Khách Hasaki thêm cùng một sản phẩm nhiều lần vào giỏ hàng](minh_hoa.png)

*Khách Hasaki thêm cùng một sản phẩm nhiều lần vào giỏ hàng*

Khách **Hasaki** thường thêm cùng một sản phẩm nhiều lần (từ trang sản phẩm, từ "mua lại", từ danh sách yêu thích), và nhân viên bán sỉ dán **nhiều dòng từ bảng tính** vào giỏ. Giỏ phải **gộp sản phẩm trùng** (cộng số lượng), giữ **thứ tự thêm lần đầu** để khách dễ đối chiếu, và giới hạn mỗi sản phẩm tối đa 50 cái.

Bản cũ lưu giỏ bằng list các cặp và tìm sản phẩm trùng bằng vòng lặp; giỏ sỉ vài nghìn dòng mất vài giây. Nhóm kỹ thuật đổi sang **dict** SKU -> số lượng (dict giữ thứ tự thêm khóa) và muốn biết cái giá phải trả về **bộ nhớ**: viết chức năng đo `sys.getsizeof` của list, set, dict chứa cùng n SKU.

Bạn xây dựng module **"Hasaki Cart Merge CLI"**.

### 2. Yêu cầu nghiệp vụ

Giỏ ban đầu có `SRM0101 x2`, `TONER22 x1`. Dòng sản phẩm dạng `SKU xSỐ`: SKU 4 đến 10 chữ cái hoặc chữ số (không phân biệt hoa thường), số lượng 1 đến 50.

**Chức năng 1 — Xem giỏ.**

**Chức năng 2 — Thêm sản phẩm** (trùng thì cộng dồn, giữ vị trí cũ; tổng vượt 50 bị từ chối).

**Chức năng 3 — Bỏ sản phẩm.**

**Chức năng 4 — Dán nhiều dòng** cách nhau dấu chấm phẩy: kiểm tra hết, có dòng lỗi thì **giỏ không đổi**.

**Chức năng 5 — Đo bộ nhớ** với n = 1.000, 10.000, 100.000.

**Chức năng 6 — Thoát.**

Thông báo lỗi: `Dòng sản phẩm sai dạng: <dòng>`, `Mỗi sản phẩm tối đa 50 cái: <SKU>`, `Giỏ không có <SKU>`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== HASAKI - GIỎ HÀNG =====
1. Xem giỏ
2. Thêm sản phẩm
3. Bỏ sản phẩm
4. Dán nhiều dòng từ bảng tính
5. Đo bộ nhớ list, set, dict
6. Thoát
Chọn chức năng (1-6): 1
SRM0101 x2, TONER22 x1

[menu chính]
Chọn chức năng (1-6): 2
Sản phẩm: srm0101 x3
Giỏ có SRM0101 x5.

[menu chính]
Chọn chức năng (1-6): 2
Sản phẩm: SRM0101 x46
Lỗi: Mỗi sản phẩm tối đa 50 cái: SRM0101

[menu chính]
Chọn chức năng (1-6): 2
Sản phẩm: KEM x2
Lỗi: Dòng sản phẩm sai dạng: KEM x2

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 5 in dạng sau (máy soạn đề, Python 3.13; chỉ tính vùng chứa, không tính các chuỗi):

```plaintext
n | list (byte) | set (byte) | dict (byte)
1000 | 8856 | 32984 | 26032
10000 | 85176 | 524504 | 207616
100000 | 800984 | 4194520 | 3844864
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Trùng viết khác kiểu.** `srm0101 x3` cộng vào `SRM0101`, vẫn đứng đầu giỏ.

**Bẫy 2 — Vượt 50.** Từ chối, số lượng cũ giữ nguyên.

**Bẫy 3 — Dán có dòng lỗi.** Không dòng nào được thêm (kể cả các dòng đúng đứng trước).

**Bẫy 4 — Dòng sai dạng.** Thiếu `x`, SKU quá ngắn hoặc có ký tự lạ, số lượng 0, 51, thập phân, dòng rỗng.

**Bẫy 5 — Giỏ sỉ.** 100.000 lần thêm vào giỏ 20.000 sản phẩm trong 2 giây.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Vì sao dict vừa gộp trùng O(1) vừa giữ thứ tự thêm; so sánh với list các cặp (Big-O mỗi lần thêm).
- Bảng số đo chức năng 5 trên máy bạn: set và dict tốn bộ nhớ gấp mấy lần list? Đổi bộ nhớ lấy tốc độ ở đây có đáng không?

**(2) Triển khai code**

- Viết các hàm trong `gio_hang.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 5 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session14_TH06`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-14-thuc-hanh-cli/bai-06 rồi chép các tệp vào kho: `gio_hang.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
