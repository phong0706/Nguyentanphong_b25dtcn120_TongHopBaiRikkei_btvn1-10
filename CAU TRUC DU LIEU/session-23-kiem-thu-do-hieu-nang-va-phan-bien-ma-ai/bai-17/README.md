# Đếm bước thay cho bấm giờ: ba cách tìm mã vạch lặp trên KiotViet

### 1. Bối cảnh & Vấn đề

![Máy kiểm thử tự động bận nên số đo thời gian nhảy lung tung; nhóm đếm số bước để đọc tỉ lệ khi n gấp đôi.](minh_hoa.png)

*Máy kiểm thử tự động bận nên số đo thời gian nhảy lung tung; nhóm đếm số bước để đọc tỉ lệ khi n gấp đôi.*

Bạn là kỹ sư phần mềm trong nhóm hiệu năng của KiotViet, phần mềm quản lý bán hàng cho cửa hàng bán lẻ.

Khi nhập danh mục từ Excel, phần mềm phải báo nếu có **mã vạch lặp**. Nhóm có ba cách: so từng cặp, xếp rồi so các mã kề nhau, và ghi nhớ bằng tập hợp. Máy chạy kiểm thử tự động của công ty bận nhiều việc nên số đo thời gian nhảy lung tung; trưởng nhóm đề nghị **đếm số bước** (Session 01) thay cho bấm giờ: số bước không phụ thuộc máy, vẫn đọc được tỉ lệ khi n gấp đôi như ở Lesson 04. Bạn viết ba hàm có bộ đếm, công cụ đọc tỉ lệ, rồi nghiên cứu xem số bước nói đúng tới đâu so với thời gian thật.

Nhắc lại kiến thức (Lesson 04 và Session 01):

- Đo một hàm ở các kích thước gấp đôi dần, trên **trường hợp xấu nhất**, rồi chia mỗi dòng cho dòng ngay trước. Tỉ lệ quanh 1: O(1) hoặc O(log n); quanh 2: O(n) hoặc O(n log n); quanh 4: O(n²).
- Với hàm tìm phần tử lặp, trường hợp xấu nhất là dữ liệu **không có phần tử lặp**: hàm phải đi hết mới trả lời được.
- Số bước đếm được chỉ phản ánh những thao tác mà bộ đếm tính. Thao tác không được đếm vẫn tốn thời gian thật.

### 2. Yêu cầu nghiệp vụ

Cả ba hàm trả `(có mã lặp hay không, số bước)`, dừng ngay khi gặp mã lặp đầu tiên, không sửa danh mục.

**2.1. `dup_pairs(codes)`**: so từng cặp `(i, j)`, `i < j`; mỗi phép so hai mã là một bước.

**2.2. `dup_sorted(codes)`**: xếp một **bản sao** rồi so các cặp kề nhau từ trái sang; mỗi phép so cặp kề là một bước (không đếm bước của việc xếp).

**2.3. `dup_set(codes)`**: duyệt một lượt; mỗi lần tra tập hợp là một bước.

**2.4. `steps_table(func, sizes)`**: bảng `(n, số bước)` trên trường hợp xấu nhất `list(range(n))`.

**2.5. `step_ratios(rows)`**: tỉ lệ số bước so với dòng ngay trước; dòng trước có 0 bước thì bỏ qua tỉ lệ đó.

**2.6. `guess(ratio)`** như Lesson 04 (dưới 1.5; từ 1.5 đến dưới 3; từ 3 trở lên) và **`verdict(name, func, sizes)`** in đúng mẫu ở kịch bản.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Đếm cả bước tìm thấy.** `dup_pairs(["A1", "B2", "A1", "C3"])` là `(True, 2)`; `dup_set` trên cùng dữ liệu là `(True, 3)`.

**Bẫy 2 — Rỗng và một mã.** Cả ba hàm trả `(False, 0)` với list rỗng; với một mã, `dup_set` tốn 1 bước, hai hàm kia 0 bước.

**Bẫy 3 — Chia cho 0.** Bảng `[(1, 0), (2, 1), (4, 6)]` có dòng 0 bước: `step_ratios` chỉ trả `[6.0]`.

**Bẫy 4 — Chưa đủ số liệu.** Một kích thước thì `verdict` ghi `chưa đủ số liệu`.

**Bẫy 5 — Dữ liệu lớn.** 200.000 mã: `dup_set` và `dup_sorted` xong trong **2 giây**.

**Kịch bản chạy thử.** Chạy `python dem_buoc.py` phải in ra đúng:

```plaintext
(True, 2) (True, 1) (True, 3)
so từng cặp: 499500, 1999000, 7998000, 31996000 bước → tỉ lệ cuối 4.00 → O(n²)
xếp rồi so kề: 999, 1999, 3999, 7999 bước → tỉ lệ cuối 2.00 → O(n) hoặc O(n log n)
tập hợp: 1000, 2000, 4000, 8000 bước → tỉ lệ cuối 2.00 → O(n) hoặc O(n log n)
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ ba phần sau:

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của từng hàm trong trường hợp thường và trong từng bẫy.
- Công thức số bước theo n của ba hàm ở trường hợp xấu nhất; kiểm tra bằng bảng n = 4, 8, 16 tính tay.
- Giải thuật `dup_sorted` từng bước và lưu đồ; nêu rõ bước nào **không** được bộ đếm tính.
- Bộ dữ liệu thử: ít nhất 6 đầu vào phủ đủ 5 bẫy, ghi kết quả mong đợi và kết quả chạy thật của cả ba hàm.

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `dem_buoc.py`. Không đổi tên, tham số, chuỗi thông báo; không dùng `collections`.
- Xử lý đủ 5 bẫy; `python dem_buoc.py` in đúng kịch bản; `pytest -q` xanh cả 27 test có sẵn.

**(3) Nghiên cứu mở rộng (viết vào mục cuối của `PHAN_TICH.md`, mức AI-1)**

- Tạo `nghien_cuu.py`: đo thời gian thật của ba hàm bằng `timeit` ở n = 1.000, 2.000, 4.000, 8.000 trên `list(range(n))` (tạo dữ liệu ngoài phần bấm giờ, giữ lần nhỏ nhất). Ghi phiên bản Python và máy đo.
- Lập bảng: với mỗi hàm, tỉ lệ **số bước** và tỉ lệ **thời gian** khi n gấp đôi. Hai tỉ lệ khớp nhau ở hàm nào?
- `dup_sorted` và `dup_set` có số bước gần bằng nhau. Thời gian thật có bằng nhau không? Phần việc nào của `dup_sorted` bộ đếm đã bỏ qua? Đo riêng `sorted` ở n = 8.000 trên danh mục đã xếp sẵn và trên danh mục bị xáo trộn (`random.Random(1).shuffle`): hai con số khác nhau thế nào, vì sao?
- Kết luận: khi nào đếm bước đủ để kết luận độ phức tạp, khi nào phải đo thời gian. Đề xuất cách đếm công bằng hơn cho `dup_sorted`. Ghi nguồn đã đọc.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session23_Ex17`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-23-kiem-thu-do-hieu-nang-va-phan-bien-ma-ai/bai-17 rồi chép các tệp vào kho: `dem_buoc.py`, `test_dem_buoc.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `dem_buoc.py`, tạo `nghien_cuu.py` cho phần nghiên cứu.
4. Mức AI của bài: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
