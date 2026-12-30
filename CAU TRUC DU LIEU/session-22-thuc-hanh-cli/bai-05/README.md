# Hệ thống ghép phụ kiện theo ngân sách của FPT Shop

### 1. Bối cảnh & Vấn đề

![Khách mua điện thoại ở FPT Shop còn dư ngân sách để mua hai phụ kiện](minh_hoa.png)

*Khách mua điện thoại ở FPT Shop còn dư ngân sách để mua hai phụ kiện*

Sau khi chọn điện thoại, khách của **FPT Shop** thường còn một khoản ngân sách và nhờ nhân viên gợi ý **hai phụ kiện**: vừa đúng số tiền còn lại, hoặc sát nhất mà không vượt. Danh mục phụ kiện trên máy quầy luôn được **xếp tăng dần theo giá** (cùng giá thì theo mã).

Bản cũ thử **mọi cặp**, không dùng đến thứ tự đã xếp; với danh mục toàn chuỗi (300.000 dòng), mỗi lượt gợi ý mất vài phút. Yêu cầu mới: dùng **hai con trỏ** (Session 21, Lesson 02) đi từ hai đầu danh mục; khi thêm phụ kiện mới phải **chèn đúng chỗ** để danh mục luôn xếp.

Bạn xây dựng **"FPT Shop Accessory Match CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_catalog()` gồm 8 bộ `(giá, mã, tên)` đã xếp. Số tiền nhập từ 1.000 đến 50.000.000, được viết dấu chấm (`check_amount` có sẵn). Một cặp in dạng `<mã> <tên> (<giá>) + <mã> <tên> (<giá>)`, món rẻ hơn in trước.

- **Chức năng 1 — Xem danh mục**, cuối cùng `Có <n> phụ kiện`.

- **Chức năng 2 — Ghép vừa đúng ngân sách**: in `<ngân sách>: <cặp>, <s> bước` hoặc `<ngân sách>: không có hai món nào vừa đúng, <s> bước`. Số bước là số lần tính tổng của hai con trỏ.

- **Chức năng 3 — Ghép sát ngân sách nhất** (tổng lớn nhất không vượt ngân sách): in `<ngân sách>: <cặp>, còn dư <số tiền>` hoặc `<ngân sách>: không đủ mua hai món`.

- **Chức năng 4 — Thêm phụ kiện** (giá, mã `FS` và 3 chữ số, tên 1 đến 40 ký tự): in `Đã thêm <mã> ở vị trí <i>` (từ 1).

- **Chức năng 5 — Thoát**: in `Danh mục có <n> phụ kiện. Tạm biệt!`.

Thông báo lỗi (in sau `Lỗi: `): `Số tiền phải là số nguyên từ 1000 đến 50000000`, `Mã phụ kiện phải có dạng FS và 3 chữ số`, `Mã phụ kiện đã có: <mã>`, `Tên phụ kiện phải có từ 1 đến 40 ký tự`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== FPT SHOP - GHÉP PHỤ KIỆN THEO NGÂN SÁCH =====
1. Xem danh mục
2. Ghép vừa đúng ngân sách
3. Ghép sát ngân sách nhất
4. Thêm phụ kiện
5. Thoát
Chọn chức năng (1-5): 1
1. FS204 | Dán màn hình | 90.000đ
2. FS201 | Ốp lưng | 150.000đ
3. FS207 | Cáp sạc nhanh | 250.000đ
4. FS209 | Giá đỡ điện thoại | 250.000đ
5. FS203 | Củ sạc 20W | 390.000đ
6. FS206 | Chuột không dây | 490.000đ
7. FS202 | Sạc dự phòng | 650.000đ
8. FS205 | Tai nghe không dây | 890.000đ
Có 8 phụ kiện

[menu chính]
Chọn chức năng (1-5): 2
Ngân sách: 800000
800.000đ: FS201 Ốp lưng (150.000đ) + FS202 Sạc dự phòng (650.000đ), 3 bước

[menu chính]
Chọn chức năng (1-5): 2
Ngân sách: 500.000
500.000đ: FS207 Cáp sạc nhanh (250.000đ) + FS209 Giá đỡ điện thoại (250.000đ), 7 bước

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Không ghép một món với chính nó.** Ngân sách 180.000đ: chỉ có một món 90.000đ nên không có cặp; hai con trỏ dừng khi gặp nhau.

**Bẫy 2 — Hai món cùng giá.** Ngân sách 500.000đ ghép được `FS207` và `FS209` (cùng 250.000đ).

**Bẫy 3 — Sát ngân sách.** Tổng bằng đúng ngân sách là sát nhất; ngân sách nhỏ hơn tổng hai món rẻ nhất, danh mục rỗng hoặc một món: không có cặp.

**Bẫy 4 — Thêm vào nhóm cùng giá.** `FS208` giá 250.000đ đứng giữa `FS207` và `FS209`; dữ liệu sai thì không thêm.

**Bẫy 5 — Danh mục lớn.** 300.000 phụ kiện trong 2 giây; số bước không vượt quá số phụ kiện trừ 1; hai hàm ghép chỉ dùng một vòng `while`.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Các bước của `exact_pair` (B1, B2, …) và lưu đồ; bảng chạy tay ngân sách 800.000đ và 180.000đ (lo, hi, tổng, dịch con trỏ nào).
- Vì sao khi tổng nhỏ hơn ngân sách thì bỏ được món ở `lo`, lớn hơn thì bỏ được món ở `hi`; điều kiện đó cần danh mục có tính chất gì.
- Thiết kế `closest_pair`: khi nào ghi kỷ lục, khi tổng không vượt thì dịch con trỏ nào và vì sao; chạy tay ngân sách 1.000.000đ.
- Big-O của hai hàm ghép và của thêm phụ kiện; so với bản thử mọi cặp.

**(2) Triển khai code**

- Viết các hàm trong `ghep_phu_kien.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session22_TH05`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-22-thuc-hanh-cli/bai-05 rồi chép các tệp vào kho: `ghep_phu_kien.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
