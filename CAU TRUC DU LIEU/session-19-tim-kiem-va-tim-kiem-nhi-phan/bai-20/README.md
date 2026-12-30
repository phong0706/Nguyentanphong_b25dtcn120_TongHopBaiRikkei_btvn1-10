# Bảng xếp hạng bưu tá GHN cập nhật theo lô

### 1. Bối cảnh & Vấn đề

![Điểm thi đua của năm mươi nghìn bưu tá đổi theo từng lô vài phút một; bảng xếp hạng phải tức thì.](minh_hoa.png)

*Điểm thi đua của năm mươi nghìn bưu tá đổi theo từng lô vài phút một; bảng xếp hạng phải tức thì.*

Bạn là kỹ sư phần mềm trong nhóm nhân sự vận hành của Giao Hàng Nhanh (GHN).

Bảng thi đua tháng xếp hạng **bưu tá** theo số đơn giao thành công. Điểm được cập nhật **theo lô**: cứ vài phút, hệ thống nhận một lô `(mã bưu tá, số đơn)`; số đơn có thể **âm** khi đơn bị hoàn (trừ điểm), nhưng điểm không bao giờ dưới 0. Bưu tá mở ứng dụng để xem **hạng** của mình; màn hình chính hiện **top** bưu tá; phòng nhân sự đếm số bưu tá trong một **khoảng điểm** để xét thưởng.

Toàn quốc có 50.000 bưu tá. Bản cũ xếp lại cả bảng sau mỗi lô, ngày cao điểm có hàng trăm lô, màn hình xếp hạng chậm. Nhóm giữ thêm một list `entries` gồm tuple `(điểm, mã)` **luôn xếp tăng dần**, cập nhật bằng `bisect` (Lesson 04), cạnh dict `score` (Session 13) để biết điểm hiện tại của từng người.

Quy ước hạng: **hạng = 1 + số người có điểm cao hơn hẳn**; người cùng điểm cùng hạng. Top: điểm **giảm dần**, cùng điểm thì mã **tăng dần**. Mẹo tuple: với điểm nguyên, `(s + 1,)` đứng trước mọi bộ `(s + 1, mã)`, nên `bisect_left(entries, (s + 1,))` là số người có điểm **không quá** `s`.

### 2. Yêu cầu nghiệp vụ

Lớp `Leaderboard` có `score` (dict mã → điểm) và `entries` (list, có sẵn trong `__init__`):

**2.1. `update(batch)`**: áp từng dòng của lô; bưu tá mới bắt đầu từ 0. Điểm đổi thì xóa bộ cũ và chèn bộ mới đúng vị trí (tìm bằng `bisect`); điểm không đổi thì bỏ qua. Trả số lần bưu tá đổi điểm.

**2.2. `rank(code)`**: hạng theo quy ước; mã chưa có trả `Chưa có bưu tá: BT99`.

**2.3. `count_between(low, high)`**: số bưu tá có điểm trong `[low, high]`, gồm cả hai đầu; khoảng ngược trả 0.

**2.4. `top(k)`**: list mã của k người đứng đầu; `k` không dương hoặc bảng rỗng trả `[]`; `k` lớn hơn số người thì trả tất cả.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Top cắt qua nhóm cùng điểm.** Bảng `(10, A), (10, B), (12, C)`: top 2 là `C, A`. Lấy hai phần tử cuối rồi đảo ngược cho ra `C, B`: sai, vì trong nhóm cùng điểm, mã nhỏ đứng **trước** trong `entries` nhưng phải được chọn trước.

**Bẫy 2 — Điểm không âm, điểm không đổi.** Trừ quá số điểm đang có thì về 0; dòng làm điểm không đổi không tính là thay đổi, `entries` không bị chèn trùng.

**Bẫy 3 — Cùng hạng.** Ba người cùng điểm cao nhất đều hạng 1; người kế tiếp hạng 4 nếu điểm thấp hơn.

**Bẫy 4 — Mã chưa có, khoảng ngược, bảng rỗng.** Trả đúng thông báo hoặc giá trị rỗng.

**Bẫy 5 — Dữ liệu lớn.** 50.000 bưu tá, 100 lô mỗi lô 500 dòng kèm `top(10)` và `rank`: xong trong **2 giây**; `entries` luôn bằng bảng xếp lại từ `score`.

**Kịch bản chạy thử.** Chạy `python bang_xep_hang_buu_ta.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
Lô 1 đổi: 5
Top 3: ['BT07', 'BT11', 'BT05']
Lô 2 đổi: 3
Bảng: [(0, 'BT11'), (35, 'BT09'), (40, 'BT05'), (42, 'BT02'), (42, 'BT07'), (42, 'BT13')]
Hạng BT02 : 1
Hạng BT07 : 1
Hạng BT13 : 1
Hạng BT11 : 6
Hạng BT99 : Chưa có bưu tá: BT99
Top 3: ['BT02', 'BT07', 'BT13'] | top 0: []
Điểm 35–42: 5 | khoảng ngược: 0
```

### 4. Yêu cầu

Bạn phụ trách trọn tính năng và phải thực hiện đủ ba phần:

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của từng phương thức, trong trường hợp thường và trong từng bẫy.
- Thiết kế `update` theo bước và lưu đồ: tìm bộ cũ, xóa, chèn bộ mới; vì sao phải giữ `score` và `entries` khớp nhau.
- Giải thích mẹo `(s + 1,)`; chạy tay `rank("BT11")` và `count_between(35, 42)` trên bảng sau lô 2 của kịch bản.
- Thiết kế `top(k)` đúng với Bẫy 1; chạy tay `top(2)` trên bảng `(10, A), (10, B), (12, C)`.
- Bộ dữ liệu thử: bảng ít nhất 6 đầu vào phủ đủ 5 bẫy, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật.
- Độ phức tạp từng phương thức theo n bưu tá, lô b dòng, k; so với xếp lại cả bảng sau mỗi lô.

**(2) Triển khai code**

- Viết thân các phương thức trong `bang_xep_hang_buu_ta.py`. Không đổi tên, tham số, thông báo; `__init__` giữ nguyên; được thêm phương thức phụ.
- Cập nhật `entries` bằng `bisect`, `insert`, `del`; không xếp lại cả `entries` (được `sorted` trên nhóm nhỏ trong `top`).
- Xử lý đủ 5 bẫy; `python bang_xep_hang_buu_ta.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 5 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở chỗ dùng mẹo tuple và chỗ cắt nhóm trong `top`.

**(3) Nghiên cứu mở rộng (viết vào mục cuối của `PHAN_TICH.md`, mức AI-1)**

- Tạo `nghien_cuu.py`: với 50.000 bưu tá, 20 lô cỡ 10, 500 và 20.000 dòng, đo thời gian của cách giữ `entries` bằng `bisect` so với cách cập nhật `score` rồi `sorted` cả bảng sau mỗi lô.
- Giải thích kết quả bằng chi phí: mỗi dòng của lô tốn bao nhiêu ở cách thứ nhất; mỗi lô tốn bao nhiêu ở cách thứ hai; lô cỡ nào thì cách thứ hai thắng.
- Kết luận gửi nhóm: lô nhỏ, đều (giờ cao điểm) và lô lớn (tổng kết cuối ngày) nên dùng cách nào. Ghi nguồn đã đọc.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session19_Ex20`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-19-tim-kiem-va-tim-kiem-nhi-phan/bai-20 rồi chép các tệp vào kho: `bang_xep_hang_buu_ta.py`, `test_bang_xep_hang_buu_ta.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `bang_xep_hang_buu_ta.py`, tạo `nghien_cuu.py` cho phần nghiên cứu.
4. Mức AI của bài: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
