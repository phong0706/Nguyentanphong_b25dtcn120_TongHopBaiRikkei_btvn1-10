# Hệ thống quét vé vào phòng chiếu của Lotte Cinema

### 1. Bối cảnh & Vấn đề

![Nhân viên soát vé Lotte Cinema quét mã vé ở cửa phòng chiếu](minh_hoa.png)

*Nhân viên soát vé Lotte Cinema quét mã vé ở cửa phòng chiếu*

Ở cửa phòng chiếu **Lotte Cinema**, nhân viên quét **mã vé** của khách. Có ba tình huống phải chặn: vé đã quét rồi (khách chụp màn hình vé gửi người khác), vé của suất chiếu khác, và vé đã được hoàn tiền. Quản lý rạp cũng cần biết bao nhiêu khách đã vào và vé nào chưa vào trước giờ chiếu.

Bản thử nghiệm lưu vé đã quét trong một list và kiểm tra bằng `in`: đúng với phòng nhỏ, nhưng màn hình sự kiện ở sân vận động (hàng chục nghìn vé) bị nghẽn ở cổng. Đội kỹ thuật yêu cầu: vé của suất chiếu là **dict** mã vé -> ghế (thứ tự bán), vé đã quét là **set** (Session 13).

Bạn xây dựng module **"Lotte Cinema Ticket Gate CLI"**.

### 2. Yêu cầu nghiệp vụ

Suất chiếu mẫu `make_show()` có sẵn: 8 vé `LT1001` đến `LT1008`. Mã vé không phân biệt hoa thường, bỏ khoảng trắng hai đầu.

**Chức năng 1 — Quét vé.**

**Chức năng 2 — Hoàn vé** (chỉ vé chưa quét; ghế được mở bán lại, vé không còn thuộc suất chiếu).

**Chức năng 3 — Thống kê** (menu phụ): `1` dòng `Đã vào k/n khách`; `2` vé chưa vào theo thứ tự bán.

**Chức năng 4 — Thoát** (in số khách đã vào).

Thông báo lỗi: `Vé không thuộc suất chiếu này: <MÃ>`, `Vé <MÃ> đã quét, ghế <ghế>`, `Vé đã quét, không hoàn được`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== LOTTE CINEMA - SOÁT VÉ =====
1. Quét vé
2. Hoàn vé
3. Thống kê suất chiếu
4. Thoát
Chọn chức năng (1-4): 1
Mã vé: LT1001
Mời vào, ghế F07.

[menu chính]
Chọn chức năng (1-4): 1
Mã vé: lt1001
Lỗi: Vé LT1001 đã quét, ghế F07

[menu chính]
Chọn chức năng (1-4): 1
Mã vé: LT2001
Lỗi: Vé không thuộc suất chiếu này: LT2001

[menu chính]
Chọn chức năng (1-4): 1
Mã vé: lt1003
Mời vào, ghế G01.

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Quét hai lần.** Lần hai báo lỗi kèm ghế, không đổi số khách đã vào.

**Bẫy 2 — Vé lạ, vé đã hoàn.** Vé suất khác và vé vừa hoàn đều báo không thuộc suất chiếu.

**Bẫy 3 — Hoàn vé đã quét.** Bị từ chối, vé vẫn tính là đã vào.

**Bẫy 4 — Thống kê.** Sau khi hoàn vé, tổng số vé giảm; danh sách chưa vào giữ thứ tự bán; tất cả đã vào thì in `không có`.

**Bẫy 5 — Sự kiện lớn.** Suất 100.000 vé, quét 50.000 vé trong 2 giây; `scan` không duyệt danh sách vé.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Vì sao vé đã quét là set mà vé của suất chiếu là dict; Big-O của `scan`, `refund`, `not_arrived`.
- Bảng `scanned` và số vé sau từng thao tác của màn hình mẫu.

**(2) Triển khai code**

- Viết các hàm trong `quet_ve.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 5 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session14_TH04`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-14-thuc-hanh-cli/bai-04 rồi chép các tệp vào kho: `quet_ve.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
