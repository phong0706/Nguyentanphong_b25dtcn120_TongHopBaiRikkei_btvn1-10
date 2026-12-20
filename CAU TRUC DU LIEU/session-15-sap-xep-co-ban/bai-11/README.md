# Trang "Được đánh giá cao" theo điểm trung bình của Lazada

### 1. Bối cảnh & Vấn đề

![Hai sản phẩm cùng hiện 4.67 sao nhưng chỉ một sản phẩm thật sự tốt hơn; trang xếp hạng phải phân biệt được.](minh_hoa.png)

*Hai sản phẩm cùng hiện 4.67 sao nhưng chỉ một sản phẩm thật sự tốt hơn; trang xếp hạng phải phân biệt được.*

Bạn là kỹ sư phần mềm trong nhóm trải nghiệm khách hàng của Lazada.

Trong mỗi danh mục, trang **"Được đánh giá cao"** xếp sản phẩm theo **điểm trung bình** (1 đến 5 sao). Hệ thống không lưu từng đánh giá mà lưu **số lượt** của từng mức sao: `counts = [số lượt 1 sao, 2 sao, 3 sao, 4 sao, 5 sao]`. Ví dụ `[0, 0, 1, 3, 9]` là 13 lượt đánh giá, tổng 3 + 12 + 45 = 60 sao, trung bình 60/13 ≈ 4.62 sao. Dữ liệu được tổng hợp từ nhiều kho nên đôi khi có bản ghi hỏng.

Trang này ảnh hưởng trực tiếp tới doanh số: khách thường chỉ xem ba hạng đầu. Một sản phẩm bị xếp sai chỗ, dù chỉ một bậc, là cơ hội bán hàng bị lấy mất của shop khác, và shop đó sẽ khiếu nại.

Quy tắc xếp hạng:

1. Điểm trung bình **cao hơn** đứng trước. So sánh trên giá trị **chính xác**, không so số đã làm tròn để hiển thị.
2. Cùng điểm trung bình: sản phẩm **nhiều lượt đánh giá hơn** đứng trước (đáng tin hơn).
3. Vẫn bằng nhau: **mã nhỏ hơn** đứng trước.

Sản phẩm **chưa có đánh giá** nào không được xếp hạng: chúng đứng sau mọi sản phẩm có hạng, theo mã tăng dần. Bản ghi hỏng bị bỏ qua. Bạn tự chọn một thuật toán đã học để xếp; không dùng `sort()`, `sorted()`. Hàm `is_valid_counts` có sẵn.

### 2. Yêu cầu nghiệp vụ

**2.1. `summary(counts)`**: trả về bộ `(tổng số sao, số lượt đánh giá)`; ví dụ `summary([0, 0, 1, 3, 9])` là `(60, 13)`.

**2.2. `rank_products(products)`**: `products` là list các bộ `(mã, counts)`. Trả về list dòng theo thứ tự:

```plaintext
1. SP201 | 4.62 sao | 13 đánh giá
- SP209 | chưa có đánh giá
Bỏ qua SP210: số đánh giá không hợp lệ
```

Dòng có hạng in điểm trung bình với **hai chữ số thập phân**. Dòng bỏ qua theo thứ tự nhận. List rỗng trả về `[]`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Chưa có đánh giá.** `[0, 0, 0, 0, 0]`: không được chia cho 0; sản phẩm vào nhóm "chưa có đánh giá", theo mã tăng dần.

**Bẫy 2 — Bản ghi hỏng.** Có số âm (`[1, 2, -1, 0, 3]`) hoặc không đủ 5 mức (`[1, 2, 3]`): in dòng bỏ qua, không làm mất sản phẩm khác.

**Bẫy 3 — Cùng điểm trung bình.** `[0, 0, 0, 1, 1]` và `[0, 0, 0, 2, 2]` đều 4.50 sao: sản phẩm 4 lượt đứng trước sản phẩm 2 lượt; cùng số lượt thì theo mã.

**Bẫy 4 — Hiển thị giống nhau nhưng điểm khác nhau.** `[0, 0, 0, 1, 2]` (14/3 ≈ 4.6667) và `[0, 0, 0, 33, 67]` (4.67 đúng) đều in `4.67`, nhưng sản phẩm thứ hai phải đứng trước. So số đã làm tròn sẽ sai bẫy này; so số thực dấu phẩy động cũng có thể sai ở những trường hợp sát nhau, nên hãy tìm cách so **không dùng phép chia**.

**Bẫy 5 — 1.500 sản phẩm.** Xếp 1.500 sản phẩm ngẫu nhiên trong 3 giây.

**Kịch bản chạy thử.** Chạy `python xep_hang_danh_gia.py` phải in ra đúng:

```plaintext
1. SP205 | 4.67 sao | 3 đánh giá
2. SP201 | 4.62 sao | 13 đánh giá
3. SP203 | 4.50 sao | 6 đánh giá
4. SP204 | 4.50 sao | 4 đánh giá
5. SP202 | 4.50 sao | 2 đánh giá
6. SP206 | 1.00 sao | 2 đánh giá
- SP207 | chưa có đánh giá
- SP209 | chưa có đánh giá
Bỏ qua SP210: số đánh giá không hợp lệ
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của hai hàm, trong trường hợp thường và trong từng bẫy.
- Thiết kế hàm "sản phẩm a đứng trước sản phẩm b": so hai điểm trung bình s₁/t₁ và s₂/t₂ mà không chia thế nào? Chứng minh ngắn vì sao cách đó đúng (t₁, t₂ dương).
- Giải thuật `rank_products` từng bước (B1, B2, …) và lưu đồ: tách ba nhóm, xếp, tạo dòng.
- Chọn thuật toán sắp xếp và nêu lý do (dữ liệu ở đây là loại nào?).
- Chạy tay kịch bản chạy thử: ghi tổng sao, số lượt của từng sản phẩm và list sau mỗi lượt xếp.
- Bộ dữ liệu thử: bảng ít nhất 6 đầu vào phủ đủ 5 bẫy, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật.
- Độ phức tạp: Big-O thời gian và bộ nhớ phụ của hai hàm, kèm lý do.

**(2) Triển khai code**

- Viết thân các hàm trong `xep_hang_danh_gia.py`. Không đổi tên, tham số, thông báo; hàm ghi "Có sẵn" giữ nguyên; được thêm hàm phụ.
- Không dùng `sort()`, `sorted()`.
- Xử lý đủ 5 bẫy; `python xep_hang_danh_gia.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 6 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở chỗ quyết định cách so sánh.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session15_Ex11`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-15-sap-xep-co-ban/bai-11 rồi chép các tệp vào kho: `xep_hang_danh_gia.py`, `test_xep_hang_danh_gia.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `xep_hang_danh_gia.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
