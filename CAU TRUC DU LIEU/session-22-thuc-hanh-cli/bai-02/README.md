# Hệ thống báo cáo số vé theo khoảng ngày của Galaxy Cinema

### 1. Bối cảnh & Vấn đề

![Quản lý rạp Galaxy Cinema xem số vé bán theo khoảng ngày](minh_hoa.png)

*Quản lý rạp Galaxy Cinema xem số vé bán theo khoảng ngày*

Quản lý cụm rạp **Galaxy Cinema** thường hỏi nhanh: "từ ngày 5 đến ngày 7 bán bao nhiêu vé?", "trung bình hai tuần qua mỗi ngày bao nhiêu?". Chương trình ở quầy trả lời bằng cách **cộng lại từng ngày** cho mỗi câu hỏi.

Với 14 ngày thì không ai để ý. Khi chuỗi rạp nạp dữ liệu nhiều năm của mọi phòng chiếu (300.000 dòng) và bảng điều khiển gửi 200.000 câu hỏi mỗi lần tải, chương trình đứng hình. Bản cũ còn tính **thiếu ngày đầu** của khoảng. Yêu cầu mới: dùng **mảng cộng dồn** (Session 21): dựng một lần, mỗi câu hỏi **một phép trừ**; thêm ngày mới thì chỉ **nối thêm một ô**.

Bạn xây dựng **"Galaxy Ticket Report CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_sales()` là số vé của 14 ngày. **Ngày tính từ 1**; khoảng ngày gồm **cả hai đầu**. `check_day` có sẵn.

- **Chức năng 1 — Xem số vé từng ngày**: `Ngày <d>: <số> vé`, cuối cùng `Có <n> ngày`.

- **Chức năng 2 — Tổng vé trong khoảng ngày**: in `Ngày <a> đến <b>: <tổng> vé`.

- **Chức năng 3 — Trung bình trong khoảng ngày**: in `Trung bình ngày <a> đến <b>: <x> vé/ngày` (1 chữ số thập phân).

- **Chức năng 4 — Thêm ngày mới** (số vé từ 0 đến 100.000): in `Đã thêm ngày <d>: <số> vé`; các chức năng 2, 3 dùng được ngày mới ngay.

- **Chức năng 5 — Thoát**: in `Tổng <t> vé trong <n> ngày. Tạm biệt!`.

Thông báo lỗi (in sau `Lỗi: `): `Ngày phải là số nguyên từ 1 đến <n>`, `Khoảng ngày không hợp lệ: <a> - <b>`, `Số vé phải là số nguyên từ 0 đến 100000`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== GALAXY CINEMA - SỐ VÉ THEO KHOẢNG NGÀY =====
1. Xem số vé từng ngày
2. Tổng vé trong khoảng ngày
3. Trung bình trong khoảng ngày
4. Thêm ngày mới
5. Thoát
Chọn chức năng (1-5): 1
Ngày 1: 120 vé
Ngày 2: 95 vé
Ngày 3: 80 vé
Ngày 4: 150 vé
Ngày 5: 210 vé
Ngày 6: 340 vé
Ngày 7: 310 vé
Ngày 8: 130 vé
Ngày 9: 90 vé
Ngày 10: 85 vé
Ngày 11: 160 vé
Ngày 12: 230 vé
Ngày 13: 360 vé
Ngày 14: 330 vé
Có 14 ngày

[menu chính]
Chọn chức năng (1-5): 2
Từ ngày: 5
Đến ngày: 7
Ngày 5 đến 7: 860 vé

[menu chính]
Chọn chức năng (1-5): 2
Từ ngày: 7
Đến ngày: 7
Ngày 7 đến 7: 310 vé

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Cả hai đầu được tính.** Ngày 5 đến 7 là ba ngày 210 + 340 + 310; khoảng một ngày (7 đến 7) cho đúng số vé của ngày đó.

**Bẫy 2 — Khoảng ngược, ngày ngoài dữ liệu.** Từ ngày lớn hơn đến ngày: báo lỗi; ngày 0 hoặc lớn hơn số ngày: báo lỗi, không lỗi chỉ số.

**Bẫy 3 — Thêm ngày mới.** Sau khi thêm ngày 15, khoảng 14 đến 15 tính được ngay; mảng cộng dồn được cập nhật **tại chỗ**, không dựng lại; số vé sai thì không thêm gì.

**Bẫy 4 — Ngày không bán vé.** Số vé 0 là hợp lệ.

**Bẫy 5 — Dữ liệu lớn.** 300.000 ngày, 200.000 câu hỏi trong 2 giây; `tickets_between` không có vòng lặp, không gọi `sum`.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Bảng mảng cộng dồn của 14 ngày mẫu; công thức tổng từ ngày `a` đến ngày `b` theo hai ô của mảng, giải thích vì sao là ô `a - 1` chứ không phải ô `a` (chạy tay khoảng 5 đến 7 và 7 đến 7).
- Vì sao thêm một ngày chỉ cần một lần `append`; nếu **sửa** số vé của một ngày cũ thì phải làm gì.
- Số phép cộng của bản cũ cho 200.000 câu hỏi trên 300.000 ngày (trường hợp xấu nhất) so với bản mới; Big-O của dựng mảng, của một câu hỏi, của thêm ngày.

**(2) Triển khai code**

- Viết các hàm trong `doanh_thu_rap.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session22_TH02`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-22-thuc-hanh-cli/bai-02 rồi chép các tệp vào kho: `doanh_thu_rap.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
