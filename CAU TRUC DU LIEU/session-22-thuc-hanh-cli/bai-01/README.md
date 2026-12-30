# Hệ thống ghép sách dùng hết phiếu quà tặng của Nhà sách Fahasa

### 1. Bối cảnh & Vấn đề

![Khách hàng Fahasa muốn dùng hết phiếu quà tặng cho hai cuốn sách](minh_hoa.png)

*Khách hàng Fahasa muốn dùng hết phiếu quà tặng cho hai cuốn sách*

Phiếu quà tặng của **Nhà sách Fahasa** không trả lại tiền thừa, nên khách thường nhờ nhân viên tìm **hai cuốn sách có tổng giá đúng bằng giá trị phiếu**. Quầy thu ngân có một chương trình nhỏ làm việc này.

Bản cũ thử **mọi cặp sách** (vét cạn). Với vài chục cuốn thì ổn, nhưng khi nạp cả kho 200.000 đầu sách, mỗi lượt tìm mất hàng phút. Bản cũ còn có lần gợi ý **một cuốn tính hai lần**. Yêu cầu mới: dùng kỹ thuật **bảng băm duyệt một lượt** (Session 21), tra trước rồi mới ghi, để mỗi lượt tìm chỉ đi qua danh sách một lần.

Bạn xây dựng **"Fahasa Gift Voucher CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_books()` gồm 8 bộ `(mã, tên, giá)` theo thứ tự nhập kho, **chưa xếp theo giá**. Số tiền nhập là số nguyên từ 1.000 đến 5.000.000, được viết dấu chấm (`check_amount` có sẵn).

- **Chức năng 1 — Xem sách**: mỗi dòng `<stt>. <mã> | <tên> | <giá>`, cuối cùng `Có <n> cuốn`.

- **Chức năng 2 — Tìm hai cuốn cho một phiếu**: in `Phiếu <giá trị>: <mã> <tên> + <mã> <tên>` (cuốn đứng trước trong kho in trước) hoặc `Phiếu <giá trị>: không có hai cuốn nào vừa đúng`.

- **Chức năng 3 — Tìm cho nhiều phiếu**: nhập `200000; 90000`, in một dòng cho mỗi phiếu theo thứ tự nhập.

- **Chức năng 4 — Thêm sách** (mã `FH` và 3 chữ số, tên 1 đến 40 ký tự, giá): in `Đã thêm <mã> | <tên> | <giá>`.

- **Chức năng 5 — Thoát**: in `Kho có <n> cuốn. Tạm biệt!`.

Thông báo lỗi (in sau `Lỗi: `): `Số tiền phải là số nguyên từ 1000 đến 5000000`, `Chưa nhập phiếu nào`, `Phiếu thứ <k>: <lỗi>`, `Mã sách phải có dạng FH và 3 chữ số`, `Mã sách đã có: <mã>`, `Tên sách phải có từ 1 đến 40 ký tự`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== FAHASA - DÙNG HẾT PHIẾU QUÀ TẶNG =====
1. Xem sách
2. Tìm hai cuốn cho một phiếu
3. Tìm cho nhiều phiếu
4. Thêm sách
5. Thoát
Chọn chức năng (1-5): 1
1. FH101 | Dế Mèn phiêu lưu ký | 65.000đ
2. FH102 | Tuổi thơ dữ dội | 120.000đ
3. FH103 | Số đỏ | 85.000đ
4. FH104 | Đất rừng phương Nam | 135.000đ
5. FH105 | Truyện Kiều | 85.000đ
6. FH106 | Nhật ký trong tù | 50.000đ
7. FH107 | Vợ nhặt | 45.000đ
8. FH108 | Lão Hạc | 115.000đ
Có 8 cuốn

[menu chính]
Chọn chức năng (1-5): 2
Giá trị phiếu: 200000
Phiếu 200.000đ: FH101 Dế Mèn phiêu lưu ký + FH104 Đất rừng phương Nam

[menu chính]
Chọn chức năng (1-5): 2
Giá trị phiếu: 170.000
Phiếu 170.000đ: FH103 Số đỏ + FH105 Truyện Kiều

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Không ghép một cuốn với chính nó.** Phiếu 240.000đ: kho chỉ có một cuốn 120.000đ nên không có cặp. Sau khi thêm `FH109` giá 120.000đ thì có.

**Bẫy 2 — Hai cuốn cùng giá.** Phiếu 170.000đ ghép được `FH103` và `FH105` (cùng 85.000đ): hai cuốn khác nhau là hợp lệ.

**Bẫy 3 — Không có cặp, kho rỗng.** Trả `None`, không lỗi chỉ số.

**Bẫy 4 — Dữ liệu nhập sai.** Số tiền có chữ, ngoài khoảng; danh sách phiếu rỗng; phiếu thứ k sai thì báo đúng số thứ tự và không in dòng nào; sách sai thì không thêm.

**Bẫy 5 — Kho lớn.** 200.000 cuốn, mỗi lượt tìm trong 2 giây; không sửa list sách.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Các bước của `find_pair` (B1, B2, …) và lưu đồ; bảng chạy tay với phiếu 200.000đ: mỗi dòng ghi cuốn đang xét, giá cần tìm, có trong từ điển chưa, từ điển sau bước đó.
- Vì sao phải tra trước rồi mới ghi (chạy tay phiếu 240.000đ theo thứ tự ngược để thấy lỗi); vì sao hai cuốn cùng giá vẫn tìm được.
- Số cặp bản vét cạn phải thử với 8 cuốn và với 200.000 cuốn; Big-O thời gian và bộ nhớ phụ của hai cách.

**(2) Triển khai code**

- Viết các hàm trong `phieu_qua.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session22_TH01`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-22-thuc-hanh-cli/bai-01 rồi chép các tệp vào kho: `phieu_qua.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
