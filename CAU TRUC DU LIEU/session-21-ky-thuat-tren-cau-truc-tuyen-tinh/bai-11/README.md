# Kỳ nghỉ k đêm rẻ nhất cho khách linh hoạt ngày đi trên iVIVU

### 1. Bối cảnh & Vấn đề

![Khách chỉ biết số đêm và ngân sách; hệ thống trượt qua bảng giá để tìm ngày nhận phòng rẻ nhất.](minh_hoa.png)

*Khách chỉ biết số đêm và ngân sách; hệ thống trượt qua bảng giá để tìm ngày nhận phòng rẻ nhất.*

Bạn là kỹ sư phần mềm trong nhóm tìm kiếm của iVIVU, nền tảng đặt phòng khách sạn và tour trực tuyến.

Nhiều khách **linh hoạt ngày đi**: họ biết muốn ở mấy đêm, nhưng ngày nào cũng được, miễn rẻ. Trang khách sạn cần mục "Kỳ nghỉ rẻ nhất": khách nhập số đêm k và ngân sách, hệ thống trả ngày nhận phòng có tổng giá thấp nhất, kèm mọi ngày nhận phòng vừa ngân sách.

Khách sạn gửi bảng giá `nightly`: `nightly[d]` là giá (nghìn đồng) của đêm thứ d, đếm từ 0. Khách nhận phòng ngày d và ở k đêm thì trả tổng `nightly[d] + ... + nightly[d + k - 1]`. Chuỗi khách sạn gửi bảng giá gộp dài tới 365.000 đêm, và k có thể tới 90.000 (gói thuê dài hạn của doanh nghiệp), nên cộng lại k đêm cho từng ngày nhận phòng là quá chậm. Nhóm dùng **cửa sổ trượt kích thước cố định** của Lesson 04: mỗi lần dời ngày nhận phòng một ngày chỉ cần cộng một đêm mới và trừ một đêm cũ.

### 2. Yêu cầu nghiệp vụ

**2.1. `window_totals(nightly, k)`**: list tổng giá của mọi kỳ nghỉ k đêm liên tiếp; phần tử thứ d là kỳ nghỉ nhận phòng ngày d. Có `len(nightly) - k + 1` kỳ nghỉ.

**2.2. `cheapest_stay(nightly, k)`**: trả `(ngày nhận phòng, tổng giá)` của kỳ nghỉ rẻ nhất; không có kỳ nghỉ nào thì `None`.

**2.3. `stays_within(nightly, k, budget)`**: list ngày nhận phòng, tăng dần, của các kỳ nghỉ có tổng giá **không vượt** ngân sách (bằng ngân sách vẫn tính).

**2.4. `stay_report(nightly, k, budget)`**: hai dòng `3 đêm rẻ nhất: nhận ngày 5, tổng 2300` và `Vừa ngân sách 2500: nhận ngày 5, 6, 7`; không ngày nào vừa thì dòng hai ghi `nhận ngày không có ngày nào`.

Nhắc lại kiến thức (Lesson 04): khi cửa sổ trượt sang phải một vị trí, tổng mới là `total + nightly[i] - nightly[i - k]`; số cửa sổ là n - k + 1.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Bằng giá.** Hai kỳ nghỉ cùng tổng thấp nhất thì chọn ngày nhận phòng **sớm nhất** (khách thấy phòng còn trống sớm hơn).

**Bẫy 2 — k lớn hơn số đêm.** Bảng giá 14 đêm, khách hỏi 15 đêm: `window_totals` trả `[]`, `cheapest_stay` trả `None`, `stays_within` trả `[]`, báo cáo trả đúng một dòng `15 đêm: bảng giá chỉ có 14 đêm`. Bảng giá rỗng xử lý như vậy.

**Bẫy 3 — k không hợp lệ.** `k <= 0` là lỗi nhập liệu: `window_totals` (và mọi hàm gọi nó) báo `ValueError("số đêm phải lớn hơn 0")`.

**Bẫy 4 — k bằng 1 và k bằng số đêm.** k = 1 trả chính bảng giá; k = n trả đúng một kỳ nghỉ.

**Bẫy 5 — Dữ liệu lớn.** 365.000 đêm, k = 90.000: `cheapest_stay` xong trong **2 giây**.

**Kịch bản chạy thử.** Chạy `python ky_nghi_re_nhat.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
3 đêm rẻ nhất: nhận ngày 5, tổng 2300
Vừa ngân sách 2500: nhận ngày 5, 6, 7
3 đêm rẻ nhất: nhận ngày 5, tổng 2300
Vừa ngân sách 2000: nhận ngày không có ngày nào
14 đêm rẻ nhất: nhận ngày 0, tổng 13150
Vừa ngân sách 14000: nhận ngày 0
15 đêm: bảng giá chỉ có 14 đêm
Lỗi: số đêm phải lớn hơn 0
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output: với từng hàm, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
- Áp dụng quy trình bốn bước của Lesson 01: lời giải tính lại từ đầu; phần việc lặp thừa giữa hai kỳ nghỉ liền nhau; kỹ thuật bỏ phần lặp; cách đối chiếu.
- Giải thuật `window_totals` từng bước (B1, B2, …) và lưu đồ; bảng chạy tay với k = 3 trên kịch bản (ít nhất sáu lần trượt đầu: đêm thêm, đêm bớt, tổng mới).
- Bộ dữ liệu thử: bảng ít nhất 6 đầu vào phủ đủ 5 bẫy ở mục 3, ghi kết quả mong đợi (tính tay) và kết quả chạy thật.
- Độ phức tạp của cách tính lại và của cửa sổ trượt; số phép cộng của mỗi cách với n = 365.000, k = 90.000.

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `ky_nghi_re_nhat.py`. Không đổi tên, tham số, chuỗi thông báo; được thêm hàm phụ.
- Trong vòng lặp trượt không gọi `sum()` của cả cửa sổ; `cheapest_stay` và `stays_within` dùng lại `window_totals`; không dùng `min()` với `index()` để tìm ngày (tự duyệt để kiểm soát trường hợp bằng giá).
- Xử lý đủ 5 bẫy ở mục 3; `python ky_nghi_re_nhat.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 6 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở dòng cập nhật tổng và ở phép so sánh chọn ngày.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session21_Ex11`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-21-ky-thuat-tren-cau-truc-tuyen-tinh/bai-11 rồi chép các tệp vào kho: `ky_nghi_re_nhat.py`, `test_ky_nghi_re_nhat.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `ky_nghi_re_nhat.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
