# Sổ kệ hàng luôn xếp theo mã ở kho phân loại GHN

### 1. Bối cảnh & Vấn đề

![Kiện lên xuống kệ liên tục; trưởng ca đếm kiện theo khoảng mã của từng tuyến giao.](minh_hoa.png)

*Kiện lên xuống kệ liên tục; trưởng ca đếm kiện theo khoảng mã của từng tuyến giao.*

Bạn là kỹ sư phần mềm trong nhóm kho vận của Giao Hàng Nhanh (GHN).

Mỗi kệ trong kho phân loại giữ một **sổ kệ**: danh sách mã kiện đang nằm trên kệ. Kiện được đặt lên và lấy đi liên tục; nhân viên tra xem kiện có trên kệ không, và trưởng ca đếm số kiện trong một **khoảng mã** (mỗi khoảng mã ứng với một tuyến giao, ví dụ `GH10000` đến `GH19999`). Nhóm giữ sổ là list mã **luôn xếp tăng dần, không trùng**, thao tác bằng module `bisect` (Lesson 04) trong một lớp `ShelfIndex`. Mã đầu vào có thể viết thường, thừa khoảng trắng; mã rỗng (máy quét lỗi) bị bỏ.

Có hai trường phái trong nhóm: **chèn đúng chỗ mỗi lần thêm** (list luôn sẵn sàng để tra), hay **thêm vào cuối rồi xếp lại khi cần tra** (thêm rất nhanh, tra phải chờ xếp). Bạn cài cách thứ nhất, rồi nghiên cứu bằng số đo xem khi nào cách thứ hai tốt hơn. Đừng đoán trước kết quả: cả hai cách đều có chỗ tốn O(n), và chỉ số đo thật mới cho biết cách nào hợp với từng loại kệ.

### 2. Yêu cầu nghiệp vụ

Lớp `ShelfIndex` có thuộc tính `codes` (list, có sẵn trong `__init__`) và các phương thức:

**2.1. `add(code)`**: chèn mã đã chuẩn hóa đúng vị trí; trả `True` nếu đã thêm, `False` nếu mã rỗng hoặc đã có.

**2.2. `remove(code)`**: bớt mã; `True` nếu đã bớt, `False` nếu không có. **`contains(code)`**: `True`/`False`.

**2.3. `rank(code)`**: số mã trên kệ **nhỏ hơn** `code` (có hay không có mã đó).

**2.4. `count_range(first, last)`**: số mã trong đoạn `[first, last]`, **gồm cả hai đầu**; đoạn ngược trả đúng từng chữ (mã in đã chuẩn hóa):

```plaintext
Khoảng mã không hợp lệ: GH10200 - GH10100
```

Mọi phương thức tìm vị trí bằng `bisect`; không duyệt list, không gọi `sort()`, `sorted()`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Mã bẩn và mã trùng.** `"gh10021"`, `" GH10088 "` được chuẩn hóa; mã đã có trả `False`; mã rỗng trả `False`, không thêm.

**Bẫy 2 — Bớt mã không có.** Bớt hai lần cùng một mã: lần hai `False`; kệ rỗng: `False`.

**Bẫy 3 — Hai đầu khoảng.** Mã đúng `first` hoặc đúng `last` được đếm; khoảng một mã `[x, x]` đếm 1 nếu có; khoảng không chứa mã nào trả 0.

**Bẫy 4 — Hạng.** `rank` của mã không có vẫn đúng (số mã nhỏ hơn nó); kệ rỗng trả 0.

**Bẫy 5 — Dữ liệu lớn.** 100.000 thao tác trộn lẫn thêm, bớt, tra, đếm: xong trong **2 giây**; cuối cùng `codes` vẫn tăng dần, không trùng.

**Kịch bản chạy thử.** Chạy `python so_ke_hang.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
Thêm 'GH10088' -> True
Thêm 'gh10021' -> True
Thêm 'GH10230' -> True
Thêm 'GH10047' -> True
Thêm ' GH10088 ' -> False
Thêm '' -> False
Thêm 'GH10160' -> True
Kệ: ['GH10021', 'GH10047', 'GH10088', 'GH10160', 'GH10230']
Bớt GH10047: True | bớt lại: False
Có gh10160? True | hạng GH10100: 2
Đếm GH10021 – GH10160: 3
Đếm GH10200 – GH10100: Khoảng mã không hợp lệ: GH10200 - GH10100
```

### 4. Yêu cầu

Bạn phụ trách trọn tính năng và phải thực hiện đủ ba phần:

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của từng phương thức, trong trường hợp thường và trong từng bẫy.
- Với mỗi phương thức, chọn `bisect_left` hay `bisect_right` và giải thích; chỉ ra chỗ phải kiểm tra `codes[i] == code` (vị trí chèn không phải vị trí tìm thấy). Lưu đồ cho `count_range`.
- Chạy tay `count_range("GH10021", "gh10160")` trên kệ của kịch bản: ghi hai vị trí và kết quả.
- Bộ dữ liệu thử: bảng ít nhất 6 đầu vào phủ đủ 5 bẫy, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật.
- Độ phức tạp từng phương thức theo n mã: tìm vị trí, chèn, xóa.

**(2) Triển khai code**

- Viết thân các phương thức trong `so_ke_hang.py`. Không đổi tên, tham số, thông báo; `normalize`, `__init__` giữ nguyên; được thêm phương thức phụ.
- Dùng `bisect`; không duyệt list, không dùng `sort()`, `sorted()`, `in` trên list, `set`.
- Xử lý đủ 5 bẫy; `python so_ke_hang.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 5 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở chỗ chọn hàm `bisect`.

**(3) Nghiên cứu mở rộng (viết vào mục cuối của `PHAN_TICH.md`, mức AI-1)**

- Tạo `nghien_cuu.py`: cài cách "thêm vào cuối, đánh dấu chưa xếp, xếp lại ngay trước lần tra kế tiếp". Với 60.000 thao tác và tỉ lệ tra 1%, 10%, 50%, đo bằng `time.perf_counter` hai cách.
- Giải thích kết quả bằng chi phí: `insort` tốn bao nhiêu mỗi lần thêm; xếp lại tốn bao nhiêu; Timsort (Session 17) xếp list "gần như đã xếp" nhanh thế nào.
- Kết luận gửi nhóm: kệ nào (nhiều thêm, ít tra; hay tra liên tục) nên dùng cách nào. Ghi nguồn đã đọc.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session19_Ex18`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-19-tim-kiem-va-tim-kiem-nhi-phan/bai-18 rồi chép các tệp vào kho: `so_ke_hang.py`, `test_so_ke_hang.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `so_ke_hang.py`, tạo `nghien_cuu.py` cho phần nghiên cứu.
4. Mức AI của bài: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
