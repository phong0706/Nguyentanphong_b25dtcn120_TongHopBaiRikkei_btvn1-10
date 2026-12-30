# Hàng chờ giao theo giờ hẹn trên ứng dụng tài xế GHN

### 1. Bối cảnh & Vấn đề

![Tài xế nhận đơn hẹn giờ liên tục; hàng chờ phải luôn đúng thứ tự, hủy đơn không được xóa nhầm.](minh_hoa.png)

*Tài xế nhận đơn hẹn giờ liên tục; hàng chờ phải luôn đúng thứ tự, hủy đơn không được xóa nhầm.*

Bạn là kỹ sư phần mềm trong nhóm ứng dụng tài xế của Giao Hàng Nhanh (GHN).

Mỗi tài xế có một **hàng chờ giao**: các đơn khách đã hẹn giờ nhận. Hàng chờ là list tuple `(giờ hẹn, mã đơn)` với giờ dạng `"HH:MM"`, **luôn xếp tăng dần** (so sánh tuple: theo giờ, cùng giờ thì theo mã đơn). Ứng dụng đọc hàng chờ từ đầu để gợi ý đơn giao tiếp theo, nên thứ tự phải đúng sau mọi thao tác thêm, hủy và lấy đơn.

Bản cũ thêm đơn bằng `append` rồi gọi `sort()` sau mỗi thao tác; ngày cao điểm có tài xế nhận vài trăm đơn hẹn giờ, ứng dụng chậm thấy rõ. Bản cũ hủy đơn bằng cách duyệt cả hàng chờ, và từng xóa nhầm đơn **cùng mã nhưng khác giờ hẹn** (khách đổi giờ, hệ thống tạo bản ghi mới). Nhóm viết lại bằng module `bisect` (Lesson 04): tìm vị trí trong khoảng log n bước, rồi chèn hoặc xóa đúng chỗ.

Một mẹo của so sánh tuple: `("09:00",)` **nhỏ hơn** mọi tuple `("09:00", mã)`, nên `bisect_left(queue, ("09:00",))` cho số đơn có giờ hẹn **trước** 09:00.

### 2. Yêu cầu nghiệp vụ

**2.1. `add(queue, time, code)`**: chèn `(time, code)` đúng vị trí, trả vị trí đã chèn. Đơn đã có đúng bộ `(time, code)` thì không chèn, trả:

```plaintext
Đơn đã có trong hàng chờ: GH203
```

**2.2. `cancel(queue, time, code)`**: xóa đúng bộ `(time, code)`; trả `True` nếu đã xóa, `False` nếu không có. Không xóa đơn cùng mã khác giờ.

**2.3. `pop_due(queue, now)`**: lấy ra khỏi hàng chờ mọi đơn có giờ hẹn **trước** `now` (giờ hẹn đúng `now` chưa đến lượt), trả list mã đơn theo thứ tự trong hàng chờ.

Cả ba hàm sửa trực tiếp `queue` và tìm vị trí bằng `bisect_left`; không duyệt cả hàng chờ, không gọi `sort()`, `sorted()`. Được dùng `insert`, `del` và lát cắt; nhớ rằng chèn và xóa giữa list vẫn dời các phần tử phía sau, nên mỗi thao tác tốn O(n) dù tìm vị trí chỉ tốn khoảng log n bước.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Cùng giờ hẹn.** Nhiều đơn cùng 09:00 xếp theo mã đơn; thêm theo thứ tự bất kỳ đều ra cùng một hàng chờ.

**Bẫy 2 — Thêm trùng.** Thêm lại `("09:00", "GH203")` trả thông báo, hàng chờ không đổi.

**Bẫy 3 — Hủy đơn không có.** Hủy hai lần cùng một đơn: lần hai trả `False`. Hủy `GH209` với giờ sai (`10:00` thay vì `10:15`) trả `False`, không xóa nhầm. Hủy trên hàng chờ rỗng trả `False`.

**Bẫy 4 — Biên của `pop_due`.** `now` sớm hơn mọi đơn trả `[]`, hàng chờ giữ nguyên; `now` muộn hơn mọi đơn lấy hết; đơn đúng giờ `now` ở lại.

**Bẫy 5 — Dữ liệu lớn.** 50.000 thao tác thêm và hủy ngẫu nhiên: xong trong **2 giây**, hàng chờ cuối cùng vẫn xếp tăng dần và đúng.

**Kịch bản chạy thử.** Chạy `python hang_cho_giao.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
Thêm GH205 09:00 -> 0
Thêm GH201 08:30 -> 0
Thêm GH203 09:00 -> 1
Thêm GH209 10:15 -> 3
Thêm GH203 09:00 -> Đơn đã có trong hàng chờ: GH203
Hàng chờ: [('08:30', 'GH201'), ('09:00', 'GH203'), ('09:00', 'GH205'), ('10:15', 'GH209')]
Hủy GH205 09:00: True
Hủy GH205 09:00: False
Hủy GH209 10:00: False
Đến 09:00, giao: ['GH201']
Đến 09:01, giao: ['GH203']
Còn lại: [('10:15', 'GH209')]
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output: với từng hàm, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
- Giải thích vì sao `cancel` phải kiểm tra `queue[i] == (time, code)` sau khi lấy vị trí chèn (lỗi "coi vị trí chèn là vị trí tìm thấy" của Lesson 04). Chạy tay `cancel(queue, "10:00", "GH209")` trên hàng chờ của kịch bản.
- Giải thích mẹo `(now,)`: tính tay `bisect_left(queue, ("09:00",))` trên hàng chờ của kịch bản và so với `bisect_left(queue, ("09:00", ""))`.
- Thiết kế từng hàm theo bước (B1, B2, …), vẽ lưu đồ cho `add`.
- Bộ dữ liệu thử: lập bảng ít nhất 6 đầu vào phủ đủ 5 bẫy ở mục 3, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật.
- Độ phức tạp mỗi thao tác theo n đơn trong hàng chờ: tìm vị trí, chèn, xóa. So với cách cũ `append` rồi `sort()`.

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `hang_cho_giao.py`. Không đổi tên, tham số, thông báo; được thêm hàm phụ.
- Tìm vị trí bằng `bisect_left`; không duyệt cả hàng chờ; không dùng `sort()`, `sorted()`, `remove()`, `in` trên list.
- Xử lý đủ 5 bẫy ở mục 3; `python hang_cho_giao.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 5 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở chỗ kiểm tra vị trí chèn.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session19_Ex12`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-19-tim-kiem-va-tim-kiem-nhi-phan/bai-12 rồi chép các tệp vào kho: `hang_cho_giao.py`, `test_hang_cho_giao.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `hang_cho_giao.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
