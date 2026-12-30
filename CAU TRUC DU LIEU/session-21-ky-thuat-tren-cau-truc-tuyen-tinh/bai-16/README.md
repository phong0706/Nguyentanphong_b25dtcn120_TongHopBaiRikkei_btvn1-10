# Đối soát hóa đơn gộp với hai sổ đã xếp trên iVIVU

### 1. Bối cảnh & Vấn đề

![Mỗi hóa đơn gộp là một khoản tiền phòng cộng một khoản phụ thu nằm ở hai sổ khác nhau.](minh_hoa.png)

*Mỗi hóa đơn gộp là một khoản tiền phòng cộng một khoản phụ thu nằm ở hai sổ khác nhau.*

Bạn là kỹ sư phần mềm trong nhóm kế toán của iVIVU, nền tảng đặt phòng khách sạn và tour trực tuyến.

Cuối kỳ, khách sạn gửi iVIVU các **hóa đơn gộp**: mỗi hóa đơn là tổng của **một khoản tiền phòng** (ghi trong sổ của iVIVU) và **một khoản phụ thu** (ghi trong sổ của khách sạn: ăn sáng, giường phụ, trả phòng muộn). Kế toán cần biết mỗi hóa đơn khớp với khoản nào ở mỗi sổ. Hai sổ được xuất từ hai hệ thống, **đều đã xếp tăng dần** theo số tiền (nghìn đồng), độ dài khác nhau, và có thể có các khoản cùng số tiền.

Khác với các bài ghép cặp trước, hai phần tử ở đây nằm ở **hai list khác nhau**: không có chuyện "ghép với chính nó", và một số tiền xuất hiện ở cả hai sổ vẫn là một cặp hợp lệ. Cuối quý mỗi sổ có 200.000 khoản, nên vét cạn O(n·m) không dùng được. Nhóm cần bạn mở rộng **hai con trỏ** (Lesson 02) sang hai list, cài thêm phương án **bảng băm** (Lesson 03), rồi so sánh để chọn.

### 2. Yêu cầu nghiệp vụ

**2.1. `match_brute(rooms, extras, invoice)`**: vét cạn làm bản đối chiếu, trả `(i, j)` đầu tiên với `rooms[i] + extras[j] == invoice`, hoặc `None`.

**2.2. `match_two_pointers(rooms, extras, invoice)`**: con trỏ `i` đi **từ đầu** sổ tiền phòng, con trỏ `j` đi **từ cuối** sổ phụ thu. Tổng nhỏ hơn hóa đơn thì tăng `i`, lớn hơn thì giảm `j`, bằng thì trả `((i, j), số bước)`; một con trỏ đi hết sổ thì trả `(None, số bước)`. Số bước là số lần tính tổng.

**2.3. `match_hash(rooms, extras, invoice)`**: ghi mọi khoản phụ thu vào từ điển (số tiền → vị trí **đầu tiên**), rồi duyệt sổ tiền phòng một lượt; trả `(i, j)` hoặc `None`. Hàm này phải đúng cả khi hai sổ **chưa xếp**.

**2.4. `match_line(rooms, extras, invoice)`**: dùng kết quả của hai con trỏ: `Hóa đơn 1080: tiền phòng 700 + phụ thu 380, 5 bước` hoặc `Hóa đơn 2000: không khớp, 6 bước`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Một sổ rỗng, hai sổ dài khác nhau.** Sổ nào rỗng cũng trả không khớp với 0 bước; điều kiện dừng phải xét **từng con trỏ với sổ của nó**.

**Bẫy 2 — Cùng số tiền ở hai sổ.** `[400]` và `[400]` với hóa đơn 800 là khớp `(0, 0)`. Hai khoản 400 cùng nằm trong sổ tiền phòng thì không được ghép với nhau.

**Bẫy 3 — Không khớp.** Hóa đơn lớn hơn mọi tổng hoặc nhỏ hơn mọi tổng: trả không khớp; số bước không vượt quá tổng độ dài hai sổ.

**Bẫy 4 — Nhiều cặp đúng.** Ba hàm có thể trả ba cặp khác nhau cho cùng một hóa đơn; kiểm tra bằng tính hợp lệ (đúng sổ, đúng tổng), không so bằng `==`.

**Bẫy 5 — Dữ liệu lớn.** 200.000 khoản mỗi sổ: hai con trỏ và bảng băm đều xong trong **2 giây**.

**Kịch bản chạy thử.** Chạy `python doi_soat_hai_so.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
Hóa đơn 1080: tiền phòng 700 + phụ thu 380, 5 bước
Hóa đơn 500: tiền phòng 300 + phụ thu 200, 3 bước
Hóa đơn 900: tiền phòng 700 + phụ thu 200, 6 bước
Hóa đơn 2000: không khớp, 6 bước
Hóa đơn 100: không khớp, 5 bước
(3, 2) (3, 2)
Hóa đơn 800: tiền phòng 400 + phụ thu 400, 1 bước | Hóa đơn 500: không khớp, 0 bước | Hóa đơn 500: không khớp, 0 bước
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ ba phần sau:

**(1) Phân tích đa giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của từng hàm trong trường hợp thường và trong từng bẫy.
- Trình bày **ba giải pháp** (vét cạn, hai con trỏ trên hai list, bảng băm): ý tưởng, các bước (B1, B2, …); hai con trỏ có lưu đồ và bảng chạy tay với hóa đơn 1080 và 900 trên kịch bản.
- Giải thích bằng lời vì sao khi tổng nhỏ hơn hóa đơn thì bỏ được khoản `rooms[i]`, khi tổng lớn hơn thì bỏ được khoản `extras[j]`; vì sao `j` phải bắt đầu từ **cuối** sổ phụ thu (thử cho cả hai con trỏ cùng đi từ đầu với hóa đơn 1080 và nêu điều gì hỏng).

**(2) So sánh và lựa chọn**

- Bảng so sánh ba giải pháp theo 5 tiêu chí: thời gian (Big-O theo n và m), bộ nhớ phụ, điều kiện dữ liệu (cần xếp hay không), số bước thực tế trên kịch bản, mức phù hợp với hai sổ 200.000 khoản.
- Kết luận: dùng giải pháp nào khi hai sổ đã xếp sẵn, giải pháp nào khi sổ chưa xếp, và vì sao vẫn giữ vét cạn.

**(3) Thiết kế và triển khai**

- Viết thân các hàm còn trống trong `doi_soat_hai_so.py`. Không đổi tên, tham số, chuỗi thông báo.
- `match_two_pointers` chỉ có một vòng `while`, không dùng `dict`, `set`, `bisect`; `match_hash` duyệt mỗi sổ đúng một lượt, không xếp lại sổ.
- Xử lý đủ 5 bẫy; `python doi_soat_hai_so.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 7 test có sẵn.
- Bộ dữ liệu thử trong `PHAN_TICH.md`: ít nhất 6 đầu vào phủ đủ 5 bẫy, ghi kết quả mong đợi và kết quả thật của cả ba giải pháp.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session21_Ex16`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-21-ky-thuat-tren-cau-truc-tuyen-tinh/bai-16 rồi chép các tệp vào kho: `doi_soat_hai_so.py`, `test_doi_soat_hai_so.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `doi_soat_hai_so.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
