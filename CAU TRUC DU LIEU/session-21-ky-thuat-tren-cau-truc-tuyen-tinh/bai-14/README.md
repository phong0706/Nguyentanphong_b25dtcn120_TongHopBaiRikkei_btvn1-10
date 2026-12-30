# Ghép hai phòng sát ngân sách nhất cho đoàn trên iVIVU

### 1. Bối cảnh & Vấn đề

![Đoàn muốn dùng gần hết ngân sách cho hai phòng mà không vượt; hệ thống báo cặp tốt nhất và số tiền dư.](minh_hoa.png)

*Đoàn muốn dùng gần hết ngân sách cho hai phòng mà không vượt; hệ thống báo cặp tốt nhất và số tiền dư.*

Bạn là kỹ sư phần mềm trong nhóm đặt phòng đoàn của iVIVU, nền tảng đặt phòng khách sạn và tour trực tuyến.

Ở bài ghép phòng trước, tổng giá hai phòng phải **bằng đúng** ngân sách, nên phần lớn yêu cầu bị trả lời "không ghép được". Các công ty lữ hành đề nghị nới quy tắc: chọn **hai phòng khác nhau có tổng giá lớn nhất mà không vượt ngân sách** (dùng gần hết ngân sách để khách được phòng tốt nhất), và cho biết còn dư bao nhiêu.

Khách sạn gửi list giá phòng (nghìn đồng mỗi đêm), chưa xếp. Chuỗi khách sạn có 100.000 phòng, mỗi lần 20 ngân sách. Vét cạn thử mọi cặp là O(n²) cho mỗi ngân sách. Nhóm muốn mở rộng **hai con trỏ** của Lesson 02: thay vì dừng khi tổng bằng ngân sách, hai con trỏ đi hết list và **ghi nhớ cặp tốt nhất đã gặp**.

Gợi ý về lập luận (bạn phải tự hoàn thiện trong phần phân tích): trên list đã xếp, khi tổng hai đầu vượt ngân sách thì phòng đắt nhất còn lại bị loại; khi tổng không vượt, cặp hiện tại là cặp tốt nhất **của phòng rẻ nhất còn lại**, nên ghi nhận rồi loại phòng đó.

### 2. Yêu cầu nghiệp vụ

**2.1. `best_pair_brute(prices, budget)`**: vét cạn làm bản đối chiếu, trả `((i, j), tổng)` với `i < j`, tổng lớn nhất không vượt ngân sách; không có thì `None`.

**2.2. `best_pair(sorted_prices, budget)`**: hai con trỏ trên list **đã xếp tăng dần**, trả `((lo, hi), tổng)` với `lo < hi`; không có thì `None`. Nếu nhiều cặp cùng tổng tốt nhất, trả cặp có **`lo` nhỏ nhất**.

**2.3. `best_line(sorted_prices, budget)`**: `Ngân sách 1450: phòng 1 và 5 (520 + 890 = 1410), dư 40` hoặc `Ngân sách 900: không có hai phòng nào vừa`. Vị trí là vị trí trong list đã xếp.

**2.4. `answer_groups(prices, budgets)`**: xếp một **bản sao** của `prices` một lần (dùng `sorted`), trả list dòng kết quả theo thứ tự ngân sách.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Không ghép một phòng với chính nó.** Hai phòng 700 và 800 với ngân sách 1400: không có cặp nào vừa (700 + 700 không phải một cặp). Hai phòng khác nhau cùng giá 700 thì vừa đúng 1400.

**Bẫy 2 — Bằng tổng.** `[100, 200, 300, 400]` với ngân sách 500 có hai cặp cùng tổng 500; trả cặp có `lo` nhỏ nhất, tức `(0, 3)`.

**Bẫy 3 — Không dừng sớm.** Gặp một cặp vừa ngân sách chưa chắc là cặp tốt nhất: với ngân sách 1500 trên kịch bản, cặp đầu tiên vừa là 450 + 950 = 1400, nhưng cặp tốt nhất là 610 + 890 = 1500.

**Bẫy 4 — Rỗng, một phòng, mọi cặp đều vượt, list gốc.** Trả `None` và dòng `không có hai phòng nào vừa`. `answer_groups` không đổi thứ tự list `prices`.

**Bẫy 5 — Dữ liệu lớn.** 100.000 phòng, 20 ngân sách: `answer_groups` xong trong **2 giây**.

**Kịch bản chạy thử.** Chạy `python ghep_sat_ngan_sach.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
Ngân sách 1500: phòng 2 và 5 (610 + 890 = 1500), dư 0
Ngân sách 1450: phòng 1 và 5 (520 + 890 = 1410), dư 40
Ngân sách 1000: phòng 0 và 1 (450 + 520 = 970), dư 30
Ngân sách 900: không có hai phòng nào vừa
Ngân sách 5000: phòng 5 và 6 (890 + 950 = 1840), dư 3160
((0, 2), 1000) ((0, 1), 1000)
None None
700
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ ba phần sau:

**(1) Phân tích đa giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của từng hàm trong trường hợp thường và trong từng bẫy.
- Trình bày **hai giải pháp**: vét cạn và hai con trỏ có ghi nhớ cặp tốt nhất. Mỗi giải pháp có ý tưởng, các bước (B1, B2, …); giải pháp hai con trỏ có lưu đồ và bảng chạy tay với ngân sách 1500 trên kịch bản (sau khi xếp).
- Giải thích bằng lời, không cần ký hiệu: (a) vì sao khi tổng vượt ngân sách thì bỏ được phòng `hi`; (b) vì sao khi tổng không vượt thì sau khi ghi nhận có thể bỏ phòng `lo` mà không mất cặp tốt hơn nào của nó; (c) vì sao dấu `>` khi cập nhật cho đúng quy tắc "lo nhỏ nhất".

**(2) So sánh và lựa chọn**

- Bảng so sánh hai giải pháp theo 5 tiêu chí: thời gian (Big-O), bộ nhớ phụ, điều kiện dữ liệu (cần xếp hay không), độ dễ kiểm thử, mức phù hợp với 100.000 phòng.
- Kết luận giải pháp dùng cho bản chạy thật; chi phí tổng của `answer_groups` theo n phòng và q ngân sách.

**(3) Thiết kế và triển khai**

- Viết thân các hàm còn trống trong `ghep_sat_ngan_sach.py`. Không đổi tên, tham số, chuỗi thông báo.
- `best_pair` chỉ có một vòng `while`, không dùng `dict`, `set`, vòng lặp lồng nhau, `bisect`; `answer_groups` chỉ xếp một lần.
- Xử lý đủ 5 bẫy; `python ghep_sat_ngan_sach.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 7 test có sẵn.
- Bộ dữ liệu thử trong `PHAN_TICH.md`: ít nhất 6 đầu vào phủ đủ 5 bẫy, ghi kết quả mong đợi và kết quả thật của cả hai giải pháp.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session21_Ex14`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-21-ky-thuat-tren-cau-truc-tuyen-tinh/bai-14 rồi chép các tệp vào kho: `ghep_sat_ngan_sach.py`, `test_ghep_sat_ngan_sach.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `ghep_sat_ngan_sach.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
