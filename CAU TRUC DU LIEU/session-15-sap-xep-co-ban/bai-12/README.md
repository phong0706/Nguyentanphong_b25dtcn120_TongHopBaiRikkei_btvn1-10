# Công cụ đo số phép so sánh cho nhóm hạ tầng Lazada

### 1. Bối cảnh & Vấn đề

![Mỗi đề xuất đổi thuật toán phải đi kèm số đo trên đủ bốn loại dữ liệu; kỹ sư dựng công cụ đo dùng chung cho cả nhóm.](minh_hoa.png)

*Mỗi đề xuất đổi thuật toán phải đi kèm số đo trên đủ bốn loại dữ liệu; kỹ sư dựng công cụ đo dùng chung cho cả nhóm.*

Bạn là kỹ sư phần mềm trong nhóm hạ tầng tìm kiếm của Lazada.

Mỗi lần có đề xuất đổi thuật toán sắp xếp ở một màn hình, nhóm phải trả lời bằng **số đo**, không bằng cảm giác. Theo Lesson 04, thước đo là **số phép so sánh hai phần tử** (không phụ thuộc máy), đo trên **đủ bốn loại dữ liệu** và kiểm tra tỉ lệ khi **gấp đôi n**. Bạn viết một công cụ nhỏ `phong_do.py` để cả nhóm dùng chung, thay cho việc mỗi người tự chép ba hàm đếm.

Yêu cầu chung: kết quả phải **lặp lại được** (cùng tham số thì cùng dữ liệu, cùng số đếm), và công cụ **không bao giờ sửa** list người dùng đưa vào, vì list đó thường là dữ liệu thật của một trang.

### 2. Yêu cầu nghiệp vụ

**2.1. `make_data(kind, n, seed=15)`**: tạo n giá khác nhau. `base = random.Random(seed).sample(range(max(1000, 10 * n)), n)` là dữ liệu **xáo trộn**; **đã xếp** là `base` xếp tăng dần; **xếp ngược** là list đã xếp đảo ngược; **gần xếp xong** là list đã xếp rồi đổi chỗ 5 cặp kề nhau, mỗi lần chọn `k = rng.randrange(n - 1)` với `rng = random.Random(seed + 1)` (n < 2 thì không đổi). Loại khác bốn loại trên: `ValueError` với thông báo `Loại dữ liệu không hợp lệ: <loại>`. Không dùng `sort()`, `sorted()` để tạo dữ liệu.

**2.2. `count(algorithm, data)`**: `algorithm` là `"selection"`, `"bubble"` (có cờ dừng sớm) hoặc `"insertion"`. Trả về số phép so sánh hai phần tử khi xếp một **bản chép** của `data` (đếm cả lần so không đổi chỗ và lần so làm vòng dịch dừng). Tên khác: `ValueError`, thông báo `Thuật toán không hợp lệ: <tên>`.

**2.3. `growth(algorithm, kind, n)`**: dòng `4950 -> 19900 (×4.02)`: số đếm với n, với 2n, và tỉ lệ (hai chữ số thập phân). `n < 2` trả về `Không đủ dữ liệu`.

**2.4. `recommend(n)`**: bốn dòng, theo thứ tự xáo trộn, gần xếp xong, đã xếp, xếp ngược; mỗi dòng dạng `xáo trộn: 4950 / 4830 / 2388 -> Insertion` (số đếm của Selection / Bubble / Insertion, rồi thuật toán ít phép so sánh nhất). Nhiều thuật toán cùng ít nhất thì nối bằng ` hoặc ` theo thứ tự Selection, Bubble, Insertion; cả ba bằng nhau thì ghi `như nhau`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Lặp lại được.** Gọi `make_data` hai lần cùng tham số phải ra cùng list; `recommend(100)` phải ra đúng các số trong kịch bản chạy thử (đó cũng là các số của bài đọc Lesson 04).

**Bẫy 2 — Không sửa dữ liệu.** Sau `count(..., data)`, `data` giữ nguyên thứ tự; ba lần gọi liên tiếp trên cùng `data` phải đếm trên cùng một đầu vào.

**Bẫy 3 — Tên sai.** `heap`, `ngẫu nhiên` báo `ValueError` đúng thông báo.

**Bẫy 4 — Hòa.** Dữ liệu đã xếp: Bubble và Insertion cùng 99; dữ liệu xếp ngược: cả ba 4950.

**Bẫy 5 — Dữ liệu quá nhỏ.** List rỗng, một phần tử: 0 phép so sánh; `growth` với `n = 1` không được chia cho 0.

**Kịch bản chạy thử.** Chạy `python phong_do.py` phải in ra đúng:

```plaintext
xáo trộn: 4950 / 4830 / 2388 -> Insertion
gần xếp xong: 4950 / 294 / 104 -> Insertion
đã xếp: 4950 / 99 / 99 -> Bubble hoặc Insertion
xếp ngược: 4950 / 4950 / 4950 -> như nhau
Insertion, gần xếp xong: 104 -> 204 (×1.96)
Selection, đã xếp: 4950 -> 19900 (×4.02)
n = 1: Không đủ dữ liệu
[988, 213, 11, 533, 753] 9 [988, 213, 11, 533, 753]
Thuật toán không hợp lệ: heap
Loại dữ liệu không hợp lệ: ngẫu nhiên
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của bốn hàm, trong trường hợp thường và trong từng bẫy.
- Viết quy trình đo từng bước (B1 chọn phép toán đếm … B6 kết luận) như Lesson 04, và chỉ ra hàm nào của công cụ làm bước nào.
- Vì sao `make_data` phải dùng `random.Random(seed)` riêng thay vì `random.sample` trực tiếp? Vì sao `count` phải xếp bản chép?
- Chạy tay `count` của ba thuật toán trên `[13, 10, 14]`: ghi từng phép so sánh.
- Đọc kết quả `recommend(100)` và hai dòng `growth`: nêu kết luận gửi nhóm (thuật toán nào cho loại dữ liệu nào, dấu hiệu O(n²) và O(n)).
- Bộ dữ liệu thử: bảng ít nhất 6 đầu vào phủ đủ 5 bẫy, mỗi dòng ghi kết quả mong đợi và kết quả chạy thật.
- Độ phức tạp: Big-O thời gian của `count` với từng thuật toán (tốt nhất, xấu nhất) và của `recommend(n)`.

**(2) Triển khai code**

- Viết thân các hàm trong `phong_do.py`. Không đổi tên, tham số, thông báo; được thêm hàm phụ.
- Không dùng `sort()`, `sorted()` (trừ trong test có sẵn).
- Xử lý đủ 5 bẫy; `python phong_do.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 5 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, mỗi bộ đếm đặt ngay trên dòng so sánh.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session15_Ex12`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-15-sap-xep-co-ban/bai-12 rồi chép các tệp vào kho: `phong_do.py`, `test_phong_do.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `phong_do.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
