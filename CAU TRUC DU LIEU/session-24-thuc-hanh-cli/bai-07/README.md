# Hệ thống tìm ngày kỷ lục lượng sạc của trạm VinFast

### 1. Bối cảnh & Vấn đề

![Bảng theo dõi trạm sạc VinFast đánh dấu những ngày lập kỷ lục lượng sạc](minh_hoa.png)

*Bảng theo dõi trạm sạc VinFast đánh dấu những ngày lập kỷ lục lượng sạc*

Mỗi trạm sạc của **VinFast** ghi lượng điện đã sạc theo ngày. Bộ phận vận hành cần biết các **ngày kỷ lục**: ngày có lượng sạc **lớn hơn hẳn mọi ngày trước đó**.

Bản đầu tiên so mỗi ngày với từng ngày đứng trước: đúng, nhưng chạy rất lâu trên dữ liệu nhiều năm. Đội kỹ thuật cần **hai giải pháp cùng kết quả**, đổi được giữa chừng. Trước khi thay bản cũ, giải pháp mới phải được **đối chiếu** với bản cũ trên hàng trăm bộ sinh theo hạt giống, rồi **đo** ở các kích thước gấp đôi dần.

Bạn xây dựng **"VinFast Record Days CLI"**.

### 2. Yêu cầu nghiệp vụ

`make_energy()` cho lượng sạc (kWh) của 10 ngày. Hai hàm trả list **số thứ tự ngày** (từ 1), không sửa list truyền vào. Ngày 1 luôn là kỷ lục.

- **Chức năng 1 — Xem lượng sạc từng ngày**, cuối cùng `Có <n> ngày`.

- **Chức năng 2 — Chọn giải pháp** (menu phụ; chương trình bắt đầu với giải pháp 2): in `Đang dùng giải pháp <1 hoặc 2>`.

- **Chức năng 3 — Tìm các ngày kỷ lục** bằng giải pháp đang chọn: in `Có <c> ngày kỷ lục: ngày 1, ngày 3, …` (không có ngày nào thì ghi `không có`).

- **Chức năng 4 — Thêm ngày mới** (0 đến 100.000 kWh): in `Đã thêm ngày <k>: <v> kWh`.

- **Chức năng 5 — Đối chiếu hai giải pháp**: nhập hạt giống (0 đến 9999) và số bộ (1 đến 5000); mỗi bộ có 0 đến 8 ngày, lượng sạc 0 đến 5. In `Hạt giống <s>: hai giải pháp khớp cả <r> bộ` hoặc `Hạt giống <s>: lệch <k>/<r> bộ, bộ lệch đầu tiên <list>`.

- **Chức năng 6 — Đo** n = 500, 1.000, 2.000 ngày trên trường hợp xấu nhất của giải pháp 1 (`benchmark` có sẵn). **Chức năng 7 — Thoát**: in `Tạm biệt!`.

Thông báo lỗi (in sau `Lỗi: `): `Giải pháp phải là 1 hoặc 2`, `Lượng sạc phải là số nguyên từ 0 đến 100000`, `Hạt giống phải là số nguyên từ 0 đến 9999`, `Số bộ phải là số nguyên từ 1 đến 5000`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== VINFAST - NGÀY KỶ LỤC LƯỢNG SẠC =====
1. Xem lượng sạc từng ngày
2. Chọn giải pháp
3. Tìm các ngày kỷ lục
4. Thêm ngày mới
5. Đối chiếu hai giải pháp
6. Đo so sánh hai giải pháp
7. Thoát
Chọn chức năng (1-7): 1
Lượng sạc (kWh): 420, 380, 510, 510, 470, 640, 300, 640, 655, 120
Có 10 ngày

[menu chính]
Chọn chức năng (1-7): 3
Có 4 ngày kỷ lục: ngày 1, ngày 3, ngày 6, ngày 9

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 6 in dạng sau (máy soạn đề, Python 3.13.18):

```plaintext
n | giải pháp 1 (ms) | giải pháp 2 (ms)
n=500 | 3.3 | 0.03
n=1000 | 13.5 | 0.05
n=2000 | 55.0 | 0.11
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Bằng kỷ lục cũ.** Ngày 4 (510 kWh) bằng ngày 3: không phải kỷ lục. Thêm ngày 655 kWh sau ngày 9 cũng vậy.

**Bẫy 2 — Ngày đầu 0 kWh.** Vẫn là kỷ lục; giá trị khởi đầu của "lớn nhất đã gặp" không được là 0.

**Bẫy 3 — Trạm chưa có dữ liệu.** List rỗng trả list rỗng.

**Bẫy 4 — Đối chiếu tái lập.** Cùng hạt giống và số bộ thì cùng kết quả: chỉ dùng `random.Random(seed)`, truyền bản sao của mỗi bộ cho từng hàm.

**Bẫy 5 — Dữ liệu lớn.** Giải pháp 2 với 600.000 ngày trong 2 giây, chỉ một vòng lặp.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Đề xuất hai giải pháp (ý tưởng, hình trên dữ liệu mẫu, mã giả); với giải pháp 2: nhớ gì giữa các bước, giá trị khởi đầu và vì sao.
- Bảng chạy tay giải pháp 2 trên dữ liệu mẫu (ngày, lượng sạc, lớn nhất đã gặp, có phải kỷ lục).
- Kết quả đối chiếu với hai hạt giống tự chọn; vì sao lượng sạc 0 đến 5 bắt lỗi "bằng kỷ lục" tốt hơn 0 đến 100.000.
- Bảng so sánh 5 tiêu chí (tốc độ, bộ nhớ, dễ đọc, dễ bảo trì, phù hợp bối cảnh) kèm số đo chức năng 6 trên máy bạn; Big-O; tỉ lệ khi n gấp đôi; chọn giải pháp.

**(2) Triển khai code**

- Viết các hàm trong `ngay_ky_luc.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session24_TH07`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-24-thuc-hanh-cli/bai-07 rồi chép các tệp vào kho: `ngay_ky_luc.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
