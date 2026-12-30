# Hệ thống tìm thời lượng xem phổ biến nhất của VieON

### 1. Bối cảnh & Vấn đề

![Nhóm nội dung VieON xem khán giả thường dừng ở phút nào của một tập phim](minh_hoa.png)

*Nhóm nội dung VieON xem khán giả thường dừng ở phút nào của một tập phim*

Nhóm nội dung của **VieON** muốn biết khán giả thường dừng xem một tập phim ở phút nào: **thời lượng xem phổ biến nhất**, tức số phút xuất hiện nhiều lượt nhất; nhiều mức cùng số lượt thì lấy **mức nhỏ nhất**.

Bản đầu tiên đếm lại cả danh sách cho từng lượt xem: đúng nhưng chậm. Một đồng nghiệp gửi **bản nháp** `mode_draft` "nhanh hơn nhiều, đã thử, chạy đúng". Anh Hùng yêu cầu kiểm chứng **theo tính chất**: nêu các điều kiện mà kết quả đúng phải thỏa, rồi thử trên hàng trăm bộ sinh theo hạt giống.

Bạn xây dựng **"VieON Mode Finder CLI"**.

### 2. Yêu cầu nghiệp vụ

`mode_v1` (đếm lại từng mức) và `mode_v2` (từ điển) cùng kết quả, không sửa list; danh sách rỗng trả `None`. `mode_draft` có sẵn, **không sửa**.

`violations(minutes, answer)` trả list tính chất bị vi phạm, xét theo thứ tự:

| Tính chất | Vi phạm khi |
|---|---|
| `rỗng phải trả None` | danh sách rỗng mà `answer` khác `None`; dừng xét |
| `không có trong dữ liệu` | `answer` không có trong danh sách; dừng xét |
| `chưa phải nhiều nhất` | có mức xuất hiện nhiều lượt hơn `answer` |
| `chưa phải nhỏ nhất trong các mức hòa` | `answer` nhiều lượt nhất nhưng có mức nhỏ hơn cùng số lượt |

- **Chức năng 1 — Xem các lượt xem**, cuối cùng `Có <n> lượt xem`.

- **Chức năng 2 — Chọn giải pháp** 1, 2 hoặc 3 (bản nháp); bắt đầu với giải pháp 2. In `Đang dùng <tên>`.

- **Chức năng 3 — Tìm thời lượng phổ biến nhất**: in `Phổ biến nhất: <m> phút, <c> lượt (<tên>)` hoặc `Chưa có lượt xem nào`.

- **Chức năng 4 — Thêm lượt xem** (1 đến 45 phút): in `Đã thêm lượt xem thứ <k>: <m> phút`.

- **Chức năng 5 — Kiểm chứng theo tính chất** giải pháp đang chọn: nhập hạt giống, số bộ (mỗi bộ 0 đến 8 lượt, số phút 1 đến 4). In `Hạt giống <s>: <tên> đạt mọi tính chất trên <r> bộ` hoặc `Hạt giống <s>: <tên> vi phạm ở <k>/<r> bộ, bộ đầu tiên <list>: <các vi phạm>`.

- **Chức năng 6 — Đo** n = 500, 1.000, 2.000 (`benchmark` có sẵn). **Chức năng 7 — Thoát**: in `Tạm biệt!`.

Thông báo lỗi (in sau `Lỗi: `): `Giải pháp phải là 1, 2 hoặc 3`, `Số phút phải là số nguyên từ 1 đến 45`, `Hạt giống phải là số nguyên từ 0 đến 9999`, `Số bộ phải là số nguyên từ 1 đến 5000`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== VIEON - THỜI LƯỢNG XEM PHỔ BIẾN NHẤT =====
1. Xem các lượt xem
2. Chọn giải pháp
3. Tìm thời lượng phổ biến nhất
4. Thêm lượt xem
5. Kiểm chứng theo tính chất
6. Đo so sánh hai giải pháp
7. Thoát
Chọn chức năng (1-7): 1
Số phút đã xem: 45, 12, 45, 3, 12, 30, 12, 45, 3, 44
Có 10 lượt xem

[menu chính]
Chọn chức năng (1-7): 3
Phổ biến nhất: 12 phút, 3 lượt (giải pháp 2)

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 6 in dạng sau (máy soạn đề, Python 3.13.18):

```plaintext
n | giải pháp 1 (ms) | giải pháp 2 (ms)
n=500 | 4.7 | 0.02
n=1000 | 18.7 | 0.04
n=2000 | 74.5 | 0.08
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Nhiều mức hòa.** 12 phút và 45 phút cùng 3 lượt: kết quả là 12.

**Bẫy 2 — Nhiều lượt hơn thắng mức nhỏ hơn.** `45 45 3` cho 45.

**Bẫy 3 — Danh sách rỗng.** Trả `None`; tính chất đầu tiên bắt bản trả 0.

**Bẫy 4 — Tái lập.** Cùng hạt giống cùng kết quả; hàm được kiểm chứng nhận bản sao của bộ.

**Bẫy 5 — Dữ liệu lớn.** `mode_v2` xử lý 400.000 lượt trong 2 giây, không gọi `count`.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Đề xuất hai giải pháp (ý tưởng, hình trên dữ liệu mẫu, mã giả).
- Với mỗi tính chất: một lời giải sai mà tính chất đó bắt được. Kết quả kiểm chứng bản nháp với hai hạt giống tự chọn và nguyên nhân lỗi.
- Bảng so sánh 5 tiêu chí (theo mẫu trong `PHAN_TICH.md`) kèm số đo chức năng 6 trên máy bạn; Big-O; tỉ lệ khi n gấp đôi; chọn giải pháp.

**(2) Triển khai code**

- Viết các hàm trong `muc_pho_bien.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session24_TH08`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-24-thuc-hanh-cli/bai-08 rồi chép các tệp vào kho: `muc_pho_bien.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
