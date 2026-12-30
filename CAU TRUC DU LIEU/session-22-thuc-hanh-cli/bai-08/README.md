# Hệ thống tìm kỳ dòng tiền thấp nhất trong tài khoản Techcombank

### 1. Bối cảnh & Vấn đề

![Chủ cửa hàng xem kỳ nào tài khoản Techcombank bị hụt tiền nhiều nhất](minh_hoa.png)

*Chủ cửa hàng xem kỳ nào tài khoản Techcombank bị hụt tiền nhiều nhất*

Ứng dụng quản lý tài chính cho hộ kinh doanh của **Techcombank** ghi **dòng tiền ròng mỗi ngày** (thu trừ chi, triệu đồng; số âm nghĩa là chi nhiều hơn thu). Chủ cửa hàng muốn biết **`k` ngày liên tiếp nào hụt tiền nhiều nhất**, tức có tổng dòng tiền ròng **nhỏ nhất**, để chuẩn bị vốn lưu động cho kỳ tương tự năm sau.

Bản đầu tiên cộng lại `k` ngày cho từng ngày bắt đầu: đúng, nhưng với lịch sử 300.000 dòng thì chờ rất lâu. Một bản "tối ưu" trước đó lại sai vì lấy **số 0 làm kỷ lục ban đầu**. Đội kỹ thuật cần **hai giải pháp cùng kết quả** `worst_period_v1` (cộng lại từng kỳ) và `worst_period_v2` (cửa sổ trượt, Session 21), đổi được giữa chừng, và **đo** để quyết định.

Bạn xây dựng **"Techcombank Cash Flow CLI"**.

### 2. Yêu cầu nghiệp vụ

`make_flows()` cho dòng tiền ròng của 15 ngày, **ngày tính từ 1**. Hai hàm trả `(ngày bắt đầu, tổng)` của kỳ có tổng nhỏ nhất, bằng nhau thì chọn kỳ **sớm nhất**; không sửa list.

- **Chức năng 1 — Xem dòng tiền từng ngày.**

- **Chức năng 2 — Chọn giải pháp** (menu phụ; chương trình bắt đầu với giải pháp 2): in `Đang dùng giải pháp <1 hoặc 2>`.

- **Chức năng 3 — Tìm kỳ thấp nhất**: nhập số ngày `k`, in `Kỳ <k> ngày: ngày <s> đến <e>, dòng tiền ròng <tổng có dấu> triệu`.

- **Chức năng 4 — Tìm cho nhiều độ dài kỳ**: nhập `3; 5; 7`, in một dòng cho mỗi độ dài.

- **Chức năng 5 — Đo** n = 2.000, 4.000, 8.000 ngày, kỳ n/4 ngày (`benchmark` có sẵn).

- **Chức năng 6 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `): `Giải pháp phải là 1 hoặc 2`, `Số ngày phải là số nguyên từ 1 đến <n>`, `Số thứ <m>: <lỗi>`, `Chưa nhập số ngày nào`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== TECHCOMBANK - KỲ DÒNG TIỀN THẤP NHẤT =====
1. Xem dòng tiền từng ngày
2. Chọn giải pháp
3. Tìm kỳ thấp nhất
4. Tìm cho nhiều độ dài kỳ
5. Đo so sánh hai giải pháp
6. Thoát
Chọn chức năng (1-6): 1
Dòng tiền ròng (triệu đồng): +12, -5, -8, +20, -3, -15, -9, -17, +30, -2, -6, -11, -4, +25, -20
Có 15 ngày

[menu chính]
Chọn chức năng (1-6): 3
Số ngày của kỳ: 3
Kỳ 3 ngày: ngày 6 đến 8, dòng tiền ròng -41 triệu

[menu chính]
Chọn chức năng (1-6): 3
Số ngày của kỳ: 1
Kỳ 1 ngày: ngày 15 đến 15, dòng tiền ròng -20 triệu

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 5 in dạng sau (máy soạn đề, Python 3.13.18):

```plaintext
n | giải pháp 1 (ms) | giải pháp 2 (ms)
n=2000 | 29.4 | 0.18
n=4000 | 111.0 | 0.35
n=8000 | 466.5 | 0.67
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Kỷ lục ban đầu.** Với `[4, 9, 6]` và `k = 2`, mọi tổng đều dương: kết quả là `(1, 13)`, không phải 0.

**Bẫy 2 — Bằng nhau chọn kỳ sớm nhất.** Với `[5, -2, -2, 5, -4]` và `k = 2`, hai kỳ cùng tổng -4: chọn kỳ bắt đầu ngày 2.

**Bẫy 3 — Kỳ một ngày, kỳ bằng cả dữ liệu.** `k = 1` là ngày hụt nhiều nhất; `k = 15` cho đúng một kỳ.

**Bẫy 4 — Số ngày không hợp lệ.** Hàm nghiệp vụ trả `None` với `k <= 0`, `k` lớn hơn số ngày, list rỗng.

**Bẫy 5 — Lịch sử dài.** Giải pháp 2 với 300.000 ngày, kỳ 100.000 ngày trong 2 giây.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Đề xuất hai giải pháp (ý tưởng, hình trên dữ liệu mẫu với kỳ 3 ngày, mã giả); với giải pháp 2: kỷ lục ban đầu là gì và vì sao không được là 0; công thức đổi vị trí `right` sang ngày bắt đầu (tính từ 1).
- Bảng chạy tay giải pháp 2 với kỳ 3 ngày cho sáu kỳ đầu (ngày thêm vào, ngày bỏ ra, tổng, kỷ lục).
- Cửa sổ trượt có còn đúng khi dữ liệu có số âm không, vì sao.
- Bảng so sánh 5 tiêu chí (tốc độ, bộ nhớ, độ dễ đọc, dễ bảo trì, phù hợp bối cảnh) kèm số đo chức năng 5 trên máy bạn; Big-O hai giải pháp; chọn giải pháp và giải thích.

**(2) Triển khai code**

- Viết các hàm trong `dong_tien.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session22_TH08`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-22-thuc-hanh-cli/bai-08 rồi chép các tệp vào kho: `dong_tien.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
