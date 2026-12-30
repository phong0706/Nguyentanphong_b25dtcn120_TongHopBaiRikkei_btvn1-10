# Công cụ lập báo cáo độ phức tạp từ bảng số đo trên KiotViet

### 1. Bối cảnh & Vấn đề

![Báo cáo điền tay ghi "khớp lý thuyết" cho một hàm có tỉ lệ quanh 1 nhưng lý thuyết ghi O(n).](minh_hoa.png)

*Báo cáo điền tay ghi "khớp lý thuyết" cho một hàm có tỉ lệ quanh 1 nhưng lý thuyết ghi O(n).*

Bạn là kỹ sư phần mềm trong nhóm hiệu năng của KiotViet, phần mềm quản lý bán hàng cho cửa hàng bán lẻ.

Mỗi chức năng được tối ưu phải kèm một **báo cáo độ phức tạp** theo mẫu của Lesson 04: một bảng hai cột (lời giải vét cạn, lời giải tối ưu) với lý thuyết, số đo, tỉ lệ khi n gấp đôi và kết luận số đo có khớp lý thuyết không. Các kỹ sư đang điền bảng bằng tay và hay sai ở dòng kết luận: có người ghi "khớp" cho một hàm đo được tỉ lệ quanh 1 trong khi lý thuyết ghi O(n). Bạn viết công cụ lập báo cáo từ bảng số đo `(n, mili giây)`.

### 2. Yêu cầu nghiệp vụ

**2.1. `ratios(rows)`**: tỉ lệ thời gian của mỗi dòng so với dòng ngay trước.

**2.2. `doubling(rows)`**: `True` nếu bảng có **ít nhất 3 dòng** và mỗi kích thước **gấp đúng hai lần** kích thước trước.

**2.3. `matches(theory, rows)`**: tỉ lệ kỳ vọng lấy từ `EXPECTED` (có sẵn): O(1) và O(log n) là 1; O(n) và O(n log n) là 2; O(n²) là 4. Trả `True` nếu **mọi** tỉ lệ đo được đều lệch khỏi tỉ lệ kỳ vọng **không quá 30%** của tỉ lệ kỳ vọng (với O(n): từ 1.4 đến 2.6). Chưa có tỉ lệ nào thì `False`.

**2.4. `column(name, theory, memory, rows)`**: list sáu ô của một cột: tên hàm trong dấu nháy ngược; lý thuyết; bộ nhớ phụ; các số đo 3 chữ số thập phân, cách nhau bằng `; `; các tỉ lệ 1 chữ số thập phân; kết luận. Kết luận là `chưa kết luận: cần ít nhất 3 kích thước gấp đôi dần` nếu `doubling` sai; `có, quanh <k>` nếu khớp; `KHÔNG, lý thuyết cần quanh <k>` nếu không khớp.

**2.5. `report(title, brute, fast)`**: các dòng Markdown đúng mẫu ở kịch bản; `brute` và `fast` là bộ `(tên hàm, lý thuyết, bộ nhớ phụ, rows)`. Nếu hai bảng số đo cùng số dòng (và khác rỗng), thêm một dòng trống và câu `Ở n = <n lớn nhất>, lời giải tối ưu nhanh hơn <k> lần.` (k làm tròn tới đơn vị).

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Số đo không khớp lý thuyết.** Báo cáo phải ghi rõ `KHÔNG`, không tự đổi lý thuyết cho khớp. Trong kịch bản, `find_bisect` bị ghi nhầm lý thuyết O(n).

**Bẫy 2 — Kích thước không gấp đôi.** Bảng 1.000, 3.000, 9.000 không đọc được theo bảng tra "n gấp đôi": chưa kết luận.

**Bẫy 3 — Ít hơn 3 kích thước, bảng rỗng.** Chưa kết luận; ô số đo và ô tỉ lệ có thể là chuỗi rỗng; không báo lỗi.

**Bẫy 4 — Biên của ngưỡng 30%.** Với O(n): tỉ lệ 2.5 còn khớp, 2.7 không khớp. Chỉ một tỉ lệ lệch là không khớp.

**Bẫy 5 — Hai bảng số đo khác số dòng.** Không có câu "nhanh hơn"; báo cáo dừng ở dòng kết luận. Không sửa các bảng số đo được truyền vào.

**Kịch bản chạy thử.** Chạy `python bao_cao_do_phuc_tap.py` phải in ra đúng:

```plaintext
### Lọc mã hàng lặp trong phiếu kiểm kho

| Mục | Lời giải vét cạn | Lời giải tối ưu |
|---|---|---|
| Hàm | `unique_brute` | `unique_fast` |
| Thời gian (lý thuyết) | O(n²) | O(n) |
| Bộ nhớ phụ | O(1) | O(n) |
| Số đo (ms) | 1.954; 7.886; 32.055; 128.966 | 0.045; 0.097; 0.189; 0.361 |
| Tỉ lệ khi n gấp đôi | 4.0; 4.1; 4.0 | 2.2; 1.9; 1.9 |
| Khớp lý thuyết? | có, quanh 4 | có, quanh 2 |

Ở n = 8000, lời giải tối ưu nhanh hơn 357 lần.

### Tìm một mã hàng

| Mục | Lời giải vét cạn | Lời giải tối ưu |
|---|---|---|
| Hàm | `find_scan` | `find_bisect` |
| Thời gian (lý thuyết) | O(n) | O(n) |
| Bộ nhớ phụ | O(1) | O(1) |
| Số đo (ms) | 0.020; 0.041; 0.080 | 0.004; 0.004; 0.005 |
| Tỉ lệ khi n gấp đôi | 2.0; 2.0 | 1.0; 1.2 |
| Khớp lý thuyết? | có, quanh 2 | KHÔNG, lý thuyết cần quanh 2 |

Ở n = 4000, lời giải tối ưu nhanh hơn 16 lần.

chưa kết luận: cần ít nhất 3 kích thước gấp đôi dần
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của năm hàm trong trường hợp thường và trong từng bẫy.
- Tính tay tỉ lệ của bốn bảng số đo trong kịch bản và khoảng chấp nhận của từng lý thuyết; ghi rõ bảng nào khớp, vì sao.
- Giải thuật `column` từng bước (B1, B2, …) và lưu đồ ba nhánh của ô kết luận.
- Giải thích vì sao báo cáo không được kết luận khi kích thước không gấp đôi, và vì sao ngưỡng dùng tỉ lệ phần trăm thay cho một con số cố định.
- Bộ dữ liệu thử: ít nhất 6 bảng số đo phủ đủ 5 bẫy, kèm kết luận mong đợi và kết quả chạy thật.

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `bao_cao_do_phuc_tap.py`. Không đổi tên, tham số, chuỗi thông báo; không sửa `EXPECTED`.
- Xử lý đủ 5 bẫy; `python bao_cao_do_phuc_tap.py` in đúng kịch bản; `pytest -q` xanh cả 25 test có sẵn.
- Mã sạch, tên biến theo snake_case, có chú thích ở ba nhánh kết luận.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session23_Ex11`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-23-kiem-thu-do-hieu-nang-va-phan-bien-ma-ai/bai-11 rồi chép các tệp vào kho: `bao_cao_do_phuc_tap.py`, `test_bao_cao_do_phuc_tap.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `bao_cao_do_phuc_tap.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
