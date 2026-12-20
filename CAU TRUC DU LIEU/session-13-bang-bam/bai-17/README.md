# Bộ nhớ đệm báo giá có giới hạn kích thước cho Xanh SM

### 1. Bối cảnh & Vấn đề

![Bộ nhớ đệm báo giá lớn dần tới khi máy chủ hết bộ nhớ; nhóm cần giữ lại giá hay dùng và bỏ giá lâu không ai hỏi.](minh_hoa.png)

*Bộ nhớ đệm báo giá lớn dần tới khi máy chủ hết bộ nhớ; nhóm cần giữ lại giá hay dùng và bỏ giá lâu không ai hỏi.*

Bài 8 của bộ bài này đã sửa bộ nhớ đệm báo giá cho Xanh SM. Sau một tháng chạy thật, nhóm hạ tầng phát hiện vấn đề mới: bộ nhớ đệm **lớn mãi không dừng**. Mỗi quãng đường mới (làm tròn 0,1 km) và mỗi loại xe là một khóa mới; sau vài tuần, máy chủ báo giá dùng hết bộ nhớ và phải khởi động lại giữa giờ cao điểm.

Nhóm quyết định giới hạn bộ nhớ đệm ở **tối đa `max_items` giá**. Khi đầy mà cần lưu giá mới, bỏ đi giá **lâu nhất chưa được dùng** (giá vừa được hỏi lại được coi là "vừa dùng", kể cả khi nó đã được lưu từ lâu). Cách này giữ lại những quãng đường được hỏi thường xuyên (sân bay, bến xe) và bỏ những quãng đường hiếm gặp.

Gợi ý về công cụ đã học: dict của Python **giữ thứ tự thêm khóa** (Lesson 04). Bạn tự thiết kế cách dùng tính chất này, hoặc chọn cách khác, miễn là mỗi thao tác trung bình O(1).

Dịch vụ tính giá `PricingService` (có sẵn) đếm số lần bị gọi trong `calls`. Khóa của bộ nhớ đệm như bài 8: tuple `(quãng đường làm tròn tới 0,1 km, loại xe)`.

### 2. Yêu cầu nghiệp vụ

**2.1. `LimitedQuoteCache(service, max_items)`**: `max_items` nhỏ hơn 1 báo `ValueError("Kích thước bộ nhớ đệm phải từ 1 trở lên")`.

**2.2. `quote(distance_km, vehicle)`**: kiểm tra loại xe trước (`Bike`, `Car`), rồi quãng đường (phải lớn hơn 0); sai thì báo lỗi và **không** tính vào thống kê:

```plaintext
Loại xe không hợp lệ: Truck
Quãng đường không hợp lệ
```

Khóa đã lưu thì trả giá đã lưu (trúng) và đánh dấu vừa dùng; chưa lưu thì (trượt) gọi dịch vụ với quãng đường đã làm tròn, nếu đầy thì bỏ khóa lâu nhất chưa dùng (loại), rồi lưu.

**2.3. `keys()`**: list khóa đang lưu, từ lâu nhất chưa dùng tới vừa dùng.

**2.4. `stats_line()`**: `Trúng 1 / Trượt 4 / Loại 2 / Đang lưu 2`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Hỏi lại là "vừa dùng".** Với `max_items = 2`: hỏi A, B, A rồi C thì B bị loại, không phải A.

**Bẫy 2 — Cùng khóa sau khi làm tròn.** 5,2 km và 5,24 km là một khóa, lần hai là trúng.

**Bẫy 3 — Yêu cầu sai.** Loại xe lạ, quãng đường 0 hoặc âm: báo đúng lỗi, không đổi dữ liệu, không đổi thống kê.

**Bẫy 4 — Kích thước biên.** `max_items = 1` luôn chỉ giữ giá mới nhất; `max_items = 0` bị từ chối.

**Bẫy 5 — Giờ cao điểm.** 200.000 yêu cầu trên 6.000 khóa khác nhau với `max_items = 1000`: xong trong 3 giây; không được duyệt toàn bộ bộ nhớ đệm ở mỗi yêu cầu.

**Kịch bản chạy thử.** Chạy `python bo_nho_dem_gia.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
35400 90700 35400
183200 [(5.2, 'Bike'), (12.0, 'Car')]
90700 [(12.0, 'Car'), (5.2, 'Car')]
Trúng 1 / Trượt 4 / Loại 2 / Đang lưu 2 | gọi dịch vụ: 4
Từ chối: Loại xe không hợp lệ: Truck
Từ chối: Quãng đường không hợp lệ
```

### 4. Yêu cầu

Bạn phụ trách trọn tính năng và phải thực hiện đủ ba phần:

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output: với từng hàm hoặc phương thức, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
- Thiết kế: dữ liệu lưu những gì để vừa tra giá O(1), vừa biết khóa nào lâu nhất chưa dùng? Vẽ trạng thái sau mỗi yêu cầu của kịch bản.
- Chạy tay năm yêu cầu đầu của kịch bản với `max_items = 2`: ghi thứ tự khóa, trúng hay trượt, khóa bị loại.
- Vì sao đánh dấu "vừa dùng" bằng cách xóa rồi thêm lại khóa vẫn là O(1) trung bình?
- Bộ dữ liệu thử: lập bảng ít nhất 6 đầu vào phủ đủ 5 bẫy ở mục 3, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật của bài làm.
- Độ phức tạp: ghi Big-O thời gian và bộ nhớ phụ của từng hàm, phương thức theo kích thước dữ liệu, kèm lý do.

**(2) Triển khai code**

- Viết thân các hàm, phương thức còn trống trong `bo_nho_dem_gia.py`. Không đổi tên, tham số, thông báo; hàm, lớp ghi "Có sẵn" giữ nguyên; được thêm thuộc tính và hàm phụ.
- Không dùng `collections`, `functools` trong `bo_nho_dem_gia.py`.
- Xử lý đủ 5 bẫy ở mục 3; `python bo_nho_dem_gia.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 6 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở những chỗ quyết định độ phức tạp.

**(3) Nghiên cứu mở rộng (viết vào mục cuối của `PHAN_TICH.md`, mức AI-1)**

- Tìm hiểu `functools.lru_cache` (Session 03 đã nhắc): tham số `maxsize`, hàm `cache_info()`, và vì sao gọi là LRU (least recently used). Tìm hiểu `collections.OrderedDict.move_to_end` và `popitem(last=False)`.
- Tạo `nghien_cuu.py`: viết lại bộ nhớ đệm bằng `OrderedDict`, và một hàm báo giá bọc bởi `lru_cache(maxsize=1000)`; đo thời gian ba cách trên cùng 100.000 yêu cầu bằng `timeit`, in `cache_info()`.
- Kết luận gửi nhóm hạ tầng: khi nào dùng `lru_cache`, khi nào cần lớp tự viết (gợi ý: cần xóa hết khi đổi giờ cao điểm, cần thống kê riêng, khóa phải làm tròn trước). Ghi nguồn đã đọc.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session13_Ex17`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-13-bang-bam/bai-17 rồi chép các tệp vào kho: `bo_nho_dem_gia.py`, `test_bo_nho_dem_gia.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `bo_nho_dem_gia.py`.
4. Mức AI của bài: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
