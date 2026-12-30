# Chọn kỹ thuật tìm hai dịch vụ khớp voucher cho từng khách sạn trên iVIVU

### 1. Bối cảnh & Vấn đề

![Nhà nghỉ có sáu dịch vụ, chuỗi lớn có 200.000 dòng giá; hệ thống phải tự chọn kỹ thuật theo số đo thật.](minh_hoa.png)

*Nhà nghỉ có sáu dịch vụ, chuỗi lớn có 200.000 dòng giá; hệ thống phải tự chọn kỹ thuật theo số đo thật.*

Bạn là kỹ sư phần mềm trong nhóm thanh toán của iVIVU, nền tảng đặt phòng khách sạn và tour trực tuyến.

Tính năng "dùng hết voucher cho hai dịch vụ" (tìm hai giá có tổng **bằng đúng** giá trị voucher) nay chạy cho hàng nghìn khách sạn rất khác nhau: nhà nghỉ có 6 dịch vụ, chuỗi lớn có 200.000 dòng giá; có nơi gửi danh sách **đã xếp theo giá**, có nơi gửi theo thứ tự hiển thị; máy chủ của một số khu vực bị giới hạn bộ nhớ. Sau buổi học về lựa chọn kỹ thuật (Lesson 03), trưởng nhóm muốn hệ thống **tự chọn kỹ thuật** cho từng yêu cầu theo một bảng quyết định, và muốn bảng đó dựa trên **số đo thật** chứ không dựa vào cảm tính.

Bảng quyết định hiện tại của nhóm (xét từ trên xuống, gặp dòng đúng đầu tiên thì dừng):

| Điều kiện | Kỹ thuật | Lý do |
|---|---|---|
| Không quá 20 giá | `vét cạn` | danh sách rất ngắn, mã đơn giản nhất |
| Danh sách đã xếp sẵn | `hai con trỏ` | O(n), không tốn bộ nhớ thêm |
| Chưa xếp, bộ nhớ hạn chế | `xếp rồi hai con trỏ` | O(n log n), không cần từ điển |
| Còn lại | `bảng băm` | O(n) trên dữ liệu chưa xếp |

### 2. Yêu cầu nghiệp vụ

**2.1. Bốn hàm tìm cặp**, đều trả hai vị trí `(i, j)` với `i < j`, hoặc `None`:

- `find_brute(prices, voucher)`: vét cạn, bản đối chiếu.
- `find_two_pointers(sorted_prices, voucher)`: hai con trỏ, chỉ gọi trên list đã xếp tăng dần.
- `find_sorted_copy(prices, voucher)`: list chưa xếp. Xếp một **bản sao** gồm các bộ `(giá, vị trí gốc)`, dùng hai con trỏ trên bản sao, rồi trả hai **vị trí gốc** (vị trí nhỏ đứng trước). List `prices` không đổi.
- `find_hash(prices, voucher)`: duyệt một lượt với từ điển.

**2.2. `choose(size, already_sorted, memory_tight)`**: trả tên kỹ thuật đúng bảng quyết định (đúng từng chữ).

**2.3. `solve(prices, voucher, already_sorted=False, memory_tight=False)`**: gọi `choose`, chạy đúng hàm tương ứng, trả `(tên kỹ thuật, kết quả)`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Vị trí gốc sau khi xếp.** `find_sorted_copy([600, 150, 480, 150, 320], 300)` phải trả `(1, 3)`: vị trí của hai giá 150 trong list gốc, không phải `(0, 1)` trong bản đã xếp.

**Bẫy 2 — Không ghép một giá với chính nó.** Chỉ có một giá 600 thì voucher 1200 không có cặp, ở cả bốn hàm.

**Bẫy 3 — Thứ tự xét của bảng quyết định.** 20 giá đã xếp sẵn vẫn là `vét cạn`; 21 giá đã xếp sẵn và bộ nhớ hạn chế là `hai con trỏ`.

**Bẫy 4 — Nhiều cặp đúng, list rỗng.** Bốn hàm có thể trả các cặp khác nhau; mọi kết quả phải hợp lệ. List rỗng: `None`.

**Bẫy 5 — Dữ liệu lớn.** 200.000 giá: `find_hash`, `find_sorted_copy`, `find_two_pointers` đều xong trong **2 giây**.

**Kịch bản chạy thử.** Chạy `python chon_ky_thuat.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
('vét cạn', (1, 5)) ('vét cạn', None)
('hai con trỏ', (5, 39)) ('hai con trỏ', None)
('bảng băm', (5, 7)) ('xếp rồi hai con trỏ', (5, 7))
50 169 (1, 3)
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ ba phần sau:

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của từng hàm trong trường hợp thường và trong từng bẫy.
- Thiết kế `find_sorted_copy`: các bước (B1, B2, …), lưu đồ, và bảng chạy tay với `[600, 150, 480, 150, 320]`, voucher 920 (ghi cả bản sao đã xếp và bước đổi về vị trí gốc).
- Bảng Big-O thời gian và bộ nhớ phụ của bốn hàm; chỉ ra hàm nào thay đổi được list đầu vào nếu viết ẩu và cách bạn tránh.
- Bộ dữ liệu thử: ít nhất 6 đầu vào phủ đủ 5 bẫy, ghi kết quả mong đợi và kết quả chạy thật.

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `chon_ky_thuat.py`. Không đổi tên, tham số, tên kỹ thuật; không dùng `collections`, `bisect`.
- Xử lý đủ 5 bẫy; `python chon_ky_thuat.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 6 test có sẵn.

**(3) Nghiên cứu mở rộng (viết vào mục cuối của `PHAN_TICH.md`, mức AI-1)**

- Tạo `nghien_cuu.py`: với n = 1.000, 2.000, 4.000 giá và một voucher không có cặp nào, đo bằng `timeit` thời gian của bốn hàm và của riêng thao tác xếp; đo `sys.getsizeof` của list giá và của từ điển chứa n giá. Ghi phiên bản Python và máy đo.
- Nhận xét tỉ lệ thời gian khi n gấp đôi của từng hàm và đối chiếu với Big-O.
- Tính **điểm hòa vốn**: khách sạn gửi danh sách chưa xếp và có q voucher. Sau bao nhiêu voucher thì "xếp một lần rồi hai con trỏ cho mỗi voucher" tốn ít thời gian hơn "bảng băm cho mỗi voucher"? Nếu trên máy bạn không có điểm hòa vốn, giải thích vì sao và nêu lợi ích còn lại của cách xếp trước.
- Đề xuất **một dòng sửa** cho bảng quyết định của nhóm (ví dụ ngưỡng 20, hoặc thêm tiêu chí số voucher), dựa trên số đo. Ghi nguồn đã đọc.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session21_Ex17`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-21-ky-thuat-tren-cau-truc-tuyen-tinh/bai-17 rồi chép các tệp vào kho: `chon_ky_thuat.py`, `test_chon_ky_thuat.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `chon_ky_thuat.py`, tạo `nghien_cuu.py` cho phần nghiên cứu.
4. Mức AI của bài: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
