# Lịch sử đơn của khách trên màn hình tổng đài GHN

### 1. Bối cảnh & Vấn đề

![Tổng đài viên cần mọi đơn của khách trong vài giây, trên kho hai trăm nghìn đơn đã xếp theo khách và thời gian.](minh_hoa.png)

*Tổng đài viên cần mọi đơn của khách trong vài giây, trên kho hai trăm nghìn đơn đã xếp theo khách và thời gian.*

Bạn là kỹ sư phần mềm trong nhóm tổng đài của Giao Hàng Nhanh (GHN).

Khi khách gọi, tổng đài viên cần **lịch sử đơn** của khách: có bao nhiêu đơn, đơn đầu tiên, đơn gần nhất, và các đơn trong một khoảng thời gian (khách hỏi "tuần trước tôi gửi gì"). Dữ liệu là list dict, mỗi đơn có `"khach"` (mã khách), `"luc"` (thời điểm tạo, chuỗi `"YYYY-MM-DD HH:MM"`, so sánh chuỗi đúng thứ tự thời gian) và `"ma"` (mã đơn). List **đã xếp tăng dần theo `(mã khách, thời điểm)`**, nên mọi đơn của một khách đứng liền nhau và theo thứ tự thời gian.

Kho có 200.000 đơn, tổng đài nhận hàng chục nghìn cuộc gọi mỗi ngày, và khách phải chờ máy trong lúc hệ thống tra. Bản cũ duyệt cả list cho mỗi cuộc gọi và đã chậm. Module `bisect` chỉ so sánh trực tiếp phần tử, trong khi ở đây phần tử là dict và cần so theo **khóa**, nên nhóm tự viết hai biến thể tìm kiếm nhị phân của Lesson 04 nhận thêm hàm khóa `key`. Hai vị trí tìm được, vị trí đầu nhóm và vị trí ngay sau nhóm, cho cả số đơn (hiệu hai vị trí) lẫn danh sách đơn (lát cắt), giống cách `bisect_right` trừ `bisect_left` đếm số học viên cùng điểm ở bài đọc.

### 2. Yêu cầu nghiệp vụ

**2.1. `lower_bound(items, key, value)`**: chỉ số nhỏ nhất `i` có `key(items[i]) >= value`, hoặc `len(items)`. **`upper_bound(items, key, value)`**: chỉ số nhỏ nhất `i` có `key(items[i]) > value`, hoặc `len(items)`. Hai hàm tự viết theo vị trí chèn của Lesson 04 (ghi `ket_qua`, tìm tiếp bên trái), không dừng khi bằng nhau.

**2.2. `orders_of(orders, customer)`**: list mã đơn của khách theo thứ tự thời gian, lấy bằng một lát cắt giữa hai vị trí; dùng khóa `by_customer` (có sẵn).

**2.3. `orders_in_period(orders, customer, start, end)`**: mã đơn của khách có thời điểm trong `[start, end)` (gồm `start`, không gồm `end`); dùng khóa `by_customer_time` (có sẵn) với giá trị tuple `(customer, start)`, `(customer, end)`. `start > end` trả:

```plaintext
Khoảng thời gian không hợp lệ: 2026-12-03 - 2026-12-01
```

**2.4. `summary(orders, customer)`**: `KH03: 3 đơn, đầu tiên GH322, gần nhất GH611`, hoặc `KH04: không có đơn`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Khách nhiều đơn.** Mọi đơn của khách phải có mặt, kể cả đơn đầu nhóm; hàm tìm nhị phân thường của Lesson 02 dừng ở một đơn bất kỳ trong nhóm.

**Bẫy 2 — Khách không có, khách nhỏ hơn hoặc lớn hơn mọi mã.** `KH04` (nằm giữa), `KH00`, `KH09` đều trả list rỗng; hai vị trí trả về bằng nhau.

**Bẫy 3 — Biên thời gian.** Đơn đúng thời điểm `end` không thuộc khoảng; khoảng `[t, t)` rỗng; khoảng ngược trả thông báo. Khóa tuple phải giữ được việc so mã khách trước, thời điểm sau.

**Bẫy 4 — List rỗng, không sửa dữ liệu.** List rỗng trả kết quả rỗng; list đơn và các dict không bị sửa.

**Bẫy 5 — Dữ liệu lớn.** 200.000 đơn, 20.000 lần `orders_of`: xong trong **2 giây** (mỗi lần O(log n + k) với k đơn của khách).

**Kịch bản chạy thử.** Chạy `python lich_su_don.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
KH03: 3 đơn, đầu tiên GH322, gần nhất GH611
KH07: 2 đơn, đầu tiên GH455, gần nhất GH620
KH04: không có đơn
KH00: không có đơn
KH09: không có đơn
['GH507']
['GH507', 'GH611']
Khoảng thời gian không hợp lệ: 2026-12-03 - 2026-12-01
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output: với từng hàm, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
- Giải thuật `lower_bound`, `upper_bound` từng bước và lưu đồ; chỉ ra đúng một chỗ khác nhau giữa hai hàm. Chạy tay cả hai với khóa mã khách và giá trị `"KH03"` trên list kịch bản.
- Giải thích vì sao `orders_in_period` dùng được `lower_bound` với tuple `(customer, start)`: so sánh tuple diễn ra thế nào khi mã khách khác nhau, khi mã khách bằng nhau.
- Bộ dữ liệu thử: lập bảng ít nhất 6 đầu vào phủ đủ 5 bẫy ở mục 3, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật.
- Độ phức tạp từng hàm theo n đơn và k đơn của khách; so với duyệt cả list.

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `lich_su_don.py`. Không đổi tên, tham số, thông báo; hàm ghi "Có sẵn" giữ nguyên; được thêm hàm phụ.
- Tự viết tìm nhị phân theo khóa; không dùng module `bisect`, `sort()`, `sorted()`; không duyệt cả list đơn.
- Xử lý đủ 5 bẫy ở mục 3; `python lich_su_don.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 5 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở chỗ khác nhau giữa hai hàm tìm.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session19_Ex13`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-19-tim-kiem-va-tim-kiem-nhi-phan/bai-13 rồi chép các tệp vào kho: `lich_su_don.py`, `test_lich_su_don.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `lich_su_don.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
