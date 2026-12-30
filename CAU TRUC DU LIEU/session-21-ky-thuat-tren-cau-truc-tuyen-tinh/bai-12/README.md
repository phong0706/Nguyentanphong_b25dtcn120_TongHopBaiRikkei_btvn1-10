# Báo cáo doanh thu theo tuần và so với kỳ trước cho chủ khách sạn trên iVIVU

### 1. Bối cảnh & Vấn đề

![Chủ khách sạn xem tổng từng tuần và so một kỳ bất kỳ với kỳ liền trước cùng số ngày.](minh_hoa.png)

*Chủ khách sạn xem tổng từng tuần và so một kỳ bất kỳ với kỳ liền trước cùng số ngày.*

Bạn là kỹ sư phần mềm trong nhóm báo cáo của iVIVU, nền tảng đặt phòng khách sạn và tour trực tuyến.

Chủ khách sạn mở trang "Doanh thu" mỗi sáng để trả lời hai câu hỏi: **mỗi tuần thu bao nhiêu**, và **một kỳ bất kỳ tăng hay giảm so với kỳ liền trước cùng số ngày** (ví dụ ngày 8 đến 14 so với ngày 1 đến 7). Trên lịch, **ngày đếm từ 1** và mỗi kỳ **gồm cả hai đầu**. Trong chương trình, `revenue[k]` là doanh thu (triệu đồng) của ngày `k + 1`.

Chuỗi khách sạn có sổ doanh thu 100.000 ngày (gộp nhiều cơ sở, nhiều năm) và trang gửi 100.000 kỳ cho các biểu đồ, nên mỗi kỳ không được cộng lại từ đầu. Nhóm dùng **mảng cộng dồn** của Lesson 04: dựng một lần, mỗi tổng là một phép trừ. Chủ khách sạn hay kéo nhầm lịch (ngày kết thúc trước ngày bắt đầu, ngày ngoài sổ), nên khoảng ngày phải được kiểm tra, và một kỳ nhập sai không được làm hỏng cả báo cáo.

### 2. Yêu cầu nghiệp vụ

**2.1. `build_prefix(revenue)`**: list dài n + 1, `prefix[0] = 0`.

**2.2. `period_total(prefix, first_day, last_day)`**: tổng từ ngày `first_day` đến hết ngày `last_day`. Hợp lệ khi `1 <= first_day <= last_day <= n`; ngược lại báo `ValueError("khoảng ngày không hợp lệ")`.

**2.3. `week_totals(prefix)`**: list tổng từng tuần 7 ngày tính từ ngày 1 (tuần 1 là ngày 1 đến 7, tuần 2 là ngày 8 đến 14, …). Tuần cuối có thể ít hơn 7 ngày.

**2.4. `growth(prefix, first_day, last_day)`**: trả `(tổng kỳ này, tổng kỳ trước, chênh lệch)`. Kỳ trước là đoạn **liền trước, cùng số ngày**: kỳ ngày 8 đến 14 (7 ngày) so với ngày 1 đến 7. Nếu kỳ trước không nằm trọn trong sổ, trả `(tổng kỳ này, None, None)`.

**2.5. `period_line(prefix, first_day, last_day)`**: `Ngày 8 đến 14: 458 triệu, kỳ trước 393, chênh +65` (chênh lệch luôn có dấu, dùng định dạng `+d`); hoặc `Ngày 3 đến 5: 186 triệu, chưa đủ dữ liệu kỳ trước`; hoặc `Ngày 5 đến 3: khoảng ngày không hợp lệ`.

**2.6. `report(revenue, periods)`**: dòng đầu `Tuần 1: 393 | Tuần 2: 458 | Tuần 3: 102` (sổ rỗng thì `Chưa có doanh thu`), sau đó mỗi kỳ một dòng. Mảng cộng dồn **chỉ dựng một lần**.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Ngày đếm từ 1, gồm hai đầu.** "Ngày 2 đến 2" là doanh thu của riêng ngày 2; phép trừ đúng là `prefix[last_day] - prefix[first_day - 1]`.

**Bẫy 2 — Khoảng sai.** Ngày kết thúc trước ngày bắt đầu, ngày 0, ngày vượt quá sổ: `period_total` báo `ValueError`; `period_line` ghi thông báo vào dòng của kỳ đó và các kỳ khác vẫn in bình thường.

**Bẫy 3 — Tuần cuối thiếu ngày, sổ rỗng.** 16 ngày cho ba tuần, tuần 3 chỉ gồm ngày 15 và 16. Sổ rỗng không có tuần nào.

**Bẫy 4 — Kỳ trước chạm đầu sổ.** Kỳ ngày 2 đến 2 có kỳ trước là ngày 1 (đủ dữ liệu); kỳ ngày 3 đến 5 cần kỳ trước ngày 0 đến 2 (không đủ). Kỳ ngày 9 đến 16 có kỳ trước ngày 1 đến 8 (vừa khít, đủ dữ liệu).

**Bẫy 5 — Dữ liệu lớn.** 100.000 ngày, 100.000 kỳ: `report` xong trong **2 giây**.

**Kịch bản chạy thử.** Chạy `python bao_cao_ky.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
Tuần 1: 393 | Tuần 2: 458 | Tuần 3: 102
Ngày 8 đến 14: 458 triệu, kỳ trước 393, chênh +65
Ngày 4 đến 6: 215 triệu, kỳ trước 131, chênh +84
Ngày 15 đến 16: 102 triệu, kỳ trước 143, chênh -41
Ngày 3 đến 5: 186 triệu, chưa đủ dữ liệu kỳ trước
Ngày 1 đến 16: 953 triệu, chưa đủ dữ liệu kỳ trước
Ngày 5 đến 3: khoảng ngày không hợp lệ
Ngày 10 đến 17: khoảng ngày không hợp lệ
Ngày 0 đến 4: khoảng ngày không hợp lệ
['Chưa có doanh thu', 'Ngày 1 đến 1: khoảng ngày không hợp lệ']
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output: với từng hàm, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
- Bảng đổi "ngày trên lịch" sang đoạn `revenue[lo:hi]` và phép trừ trên `prefix` cho: một kỳ bất kỳ; tuần thứ w; kỳ liền trước của một kỳ. Viết rõ điều kiện để kỳ trước nằm trọn trong sổ.
- Viết mảng cộng dồn của 16 ngày mẫu và chạy tay ba kỳ: ngày 8 đến 14, ngày 15 đến 16, ngày 3 đến 5.
- Bộ dữ liệu thử: bảng ít nhất 6 đầu vào phủ đủ 5 bẫy ở mục 3, ghi kết quả mong đợi (cộng tay) và kết quả chạy thật.
- Độ phức tạp của `report` theo n ngày và q kỳ; so với cách cộng lại từ đầu cho từng kỳ.

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `bao_cao_ky.py`. Không đổi tên, tham số, chuỗi thông báo; được thêm hàm phụ.
- Mọi tổng đều lấy từ mảng cộng dồn bằng phép trừ: không dùng `sum()` trên lát cắt, không cộng lại bằng vòng lặp cho từng kỳ; `week_totals` và `growth` gọi lại `period_total`.
- Xử lý đủ 5 bẫy ở mục 3; `python bao_cao_ky.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 6 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở phép trừ và ở điều kiện của kỳ trước.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session21_Ex12`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-21-ky-thuat-tren-cau-truc-tuyen-tinh/bai-12 rồi chép các tệp vào kho: `bao_cao_ky.py`, `test_bao_cao_ky.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `bao_cao_ky.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
