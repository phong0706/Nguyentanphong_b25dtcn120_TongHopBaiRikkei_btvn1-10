# Ghép hai phòng vừa đúng ngân sách cho đoàn trên iVIVU

### 1. Bối cảnh & Vấn đề

![Công ty lữ hành gửi nhiều ngân sách cùng lúc; hệ thống xếp phòng theo giá một lần rồi ghép bằng hai con trỏ.](minh_hoa.png)

*Công ty lữ hành gửi nhiều ngân sách cùng lúc; hệ thống xếp phòng theo giá một lần rồi ghép bằng hai con trỏ.*

Bạn là kỹ sư phần mềm trong nhóm đặt phòng đoàn của iVIVU, nền tảng đặt phòng khách sạn và tour trực tuyến.

Công ty lữ hành gửi cho iVIVU nhiều **yêu cầu ghép phòng** cùng lúc: mỗi yêu cầu là một ngân sách (nghìn đồng mỗi đêm) cho **hai phòng khác nhau** của cùng một khách sạn, tổng giá phải **bằng đúng** ngân sách được duyệt. Khách sạn gửi danh sách phòng còn trống là list các bộ `(mã phòng, giá)` theo **thứ tự tầng**, chưa xếp theo giá; iVIVU không được đổi thứ tự list này vì màn hình sơ đồ tầng đang dùng nó.

Chuỗi khách sạn lớn có 20.000 phòng, mỗi lần có 100 yêu cầu. Bộ nhớ của máy chủ ghép phòng bị giới hạn, nên nhóm chọn **xếp một bản sao theo giá rồi dùng hai con trỏ** (Lesson 02; `sorted` với `key` của Session 17): xếp một lần O(n log n), mỗi yêu cầu O(n) và không cần thêm từ điển cho từng yêu cầu.

### 2. Yêu cầu nghiệp vụ

**2.1. `sort_rooms(rooms)`**: trả **list mới** xếp tăng dần theo giá, cùng giá thì theo mã phòng (dùng khóa `by_price` có sẵn). List `rooms` giữ nguyên.

**2.2. `find_pair(sorted_rooms, budget)`**: hai con trỏ trên list đã xếp, trả `((lo, hi), số bước)` với `lo < hi`, hoặc `(None, số bước)`. Số bước là số lần tính tổng hai giá, kể cả lần tìm thấy.

**2.3. `pair_rooms(rooms, budget)`**: trả dòng `Ngân sách 1310: P204 (610) + P101 (700), 6 bước` (phòng rẻ đứng trước) hoặc `Ngân sách 1040: không ghép được, 6 bước`.

**2.4. `pair_many(rooms, budgets)`**: list dòng kết quả theo thứ tự ngân sách; danh sách phòng **chỉ được xếp một lần**: hàm gọi `sort_rooms` đúng một lần rồi dùng kết quả cho mọi ngân sách.

Nhắc lại kiến thức (Lesson 02): tổng hai đầu lớn hơn ngân sách thì phòng đắt nhất còn lại không thể thuộc cặp nào, vì ghép với phòng rẻ nhất còn lại đã vượt; tổng nhỏ hơn thì phòng rẻ nhất còn lại bị loại. Mỗi bước loại đúng một phòng nên n phòng cần nhiều nhất n - 1 bước. Lập luận này chỉ đúng khi list đã xếp tăng dần theo giá.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — List chưa xếp.** Hai con trỏ chỉ đúng trên dữ liệu đã xếp; gọi thẳng trên `rooms` theo thứ tự tầng sẽ bỏ sót cặp mà không báo lỗi.

**Bẫy 2 — Giữ nguyên list gốc.** Sau khi gọi các hàm, `rooms` vẫn theo thứ tự tầng (không dùng `rooms.sort()`).

**Bẫy 3 — Một phòng, hai phòng cùng giá.** Một phòng 700 không ghép được với chính nó cho ngân sách 1400; hai phòng khác mã cùng giá 700 thì ghép được, in mã nhỏ trước.

**Bẫy 4 — Không có cặp, rỗng.** Ngân sách không khớp cặp nào: `không ghép được` kèm số bước (nhiều nhất n - 1). Khách sạn hết phòng: 0 bước.

**Bẫy 5 — Dữ liệu lớn.** 20.000 phòng, 100 ngân sách: `pair_many` xong trong **2 giây**, và chỉ gọi `sort_rooms` một lần.

**Kịch bản chạy thử.** Chạy `python ghep_phong_doan.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
Ngân sách 1310: P204 (610) + P101 (700), 6 bước
Ngân sách 1400: P102 (450) + P203 (950), 1 bước
Ngân sách 1040: không ghép được, 6 bước
Ngân sách 2000: không ghép được, 6 bước
Ngân sách 1400: P501 (700) + P502 (700), 1 bước
Ngân sách 1400: không ghép được, 0 bước
('P101', 700)
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output: với từng hàm, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
- Giải thuật `find_pair` từng bước (B1, B2, …) và lưu đồ; bảng chạy tay sáu bước với ngân sách 1310 trên kịch bản (sau khi xếp).
- Giải thích bằng lời vì sao khi tổng lớn hơn ngân sách thì bỏ được phòng đắt nhất còn lại; chỉ ra câu nào trong lập luận cần dữ liệu đã xếp, kèm một ví dụ ba phòng chưa xếp cho kết quả sai.
- Bộ dữ liệu thử: bảng ít nhất 6 đầu vào phủ đủ 5 bẫy ở mục 3, ghi kết quả mong đợi (tính tay) và kết quả chạy thật.
- Độ phức tạp của `pair_many` theo n phòng và q ngân sách; so với cách xếp lại trong từng yêu cầu và với vét cạn.

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `ghep_phong_doan.py`. Không đổi tên, tham số, chuỗi thông báo; hàm ghi "Có sẵn" giữ nguyên; được thêm hàm phụ.
- `find_pair` chỉ có một vòng lặp `while`, không dùng `dict`, `set`, vòng lặp lồng nhau; xếp bằng `sorted` với khóa có sẵn, không tự viết thuật toán sắp xếp.
- Xử lý đủ 5 bẫy ở mục 3; `python ghep_phong_doan.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 6 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở hai nhánh dịch con trỏ.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session21_Ex10`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-21-ky-thuat-tren-cau-truc-tuyen-tinh/bai-10 rồi chép các tệp vào kho: `ghep_phong_doan.py`, `test_ghep_phong_doan.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `ghep_phong_doan.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
