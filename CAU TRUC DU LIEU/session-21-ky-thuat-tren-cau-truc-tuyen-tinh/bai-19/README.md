# Đếm số cách ghép hai dịch vụ dùng hết voucher trên iVIVU

### 1. Bối cảnh & Vấn đề

![Ba gói spa cùng giá 300, hai suất ăn sáng cùng giá 150: voucher 600 có bao nhiêu cách dùng hết?](minh_hoa.png)

*Ba gói spa cùng giá 300, hai suất ăn sáng cùng giá 150: voucher 600 có bao nhiêu cách dùng hết?*

Bạn là kỹ sư phần mềm trong nhóm khuyến mãi của iVIVU, nền tảng đặt phòng khách sạn và tour trực tuyến.

Trước khi phát hành một voucher, nhóm khuyến mãi muốn biết voucher đó "dễ dùng" đến đâu ở từng khách sạn: có **bao nhiêu cách** chọn hai dịch vụ để tổng giá **bằng đúng** giá trị voucher. Voucher có quá ít cách ghép sẽ bị khách phàn nàn; voucher có quá nhiều cách ghép thì khách sạn muốn xem lại bảng giá.

Điểm khó là bảng giá dịch vụ có rất nhiều **giá trùng nhau**: ba gói spa cùng giá 300, hai suất ăn sáng cùng giá 150. Hai dịch vụ khác nhau có cùng giá vẫn là hai lựa chọn khác nhau của khách. Hàm `find_pair_sum_hash` ở Lesson 03 dừng ở cặp đầu tiên nên không trả lời được câu hỏi "bao nhiêu". Chuỗi khách sạn lớn có 200.000 dòng giá, nên đếm bằng vét cạn không dùng được.

### 2. Yêu cầu nghiệp vụ

Giá tính bằng nghìn đồng, là số nguyên dương. Mỗi dịch vụ là một **vị trí** trong list.

**2.1. `count_pairs_brute(prices, voucher)`**: vét cạn làm bản đối chiếu, đếm số cặp vị trí `(i, j)` với `i < j` và tổng bằng voucher.

**2.2. `count_pairs(prices, voucher)`**: trả đúng con số như 2.1 nhưng chỉ **duyệt một lượt**, dùng từ điển ghi **số lần** mỗi giá đã xuất hiện.

**2.3. `distinct_combos(prices, voucher)`**: danh sách các **tổ hợp giá khác nhau** `(a, b)` với `a <= b` và `a + b == voucher`, xếp tăng dần theo `a`. Tổ hợp `(a, a)` chỉ hợp lệ khi giá `a` xuất hiện ít nhất hai lần.

**2.4. `combo_report(prices, voucher)`**: `Voucher 600: 6 cách ghép, 3 tổ hợp giá: 150 + 450, 200 + 400, 300 + 300`, hoặc `Voucher 999: không có cách ghép`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Nhiều dịch vụ cùng giá.** Bốn dịch vụ giá 250, voucher 500: có 6 cách ghép (chọn 2 trong 4) nhưng chỉ 1 tổ hợp giá. Với `[100, 400, 100, 400, 100]`, voucher 500: 3 × 2 = 6 cách ghép.

**Bẫy 2 — Không ghép một dịch vụ với chính nó.** Chỉ một dịch vụ giá 300 thì voucher 600 có 0 cách ghép và không có tổ hợp `(300, 300)`.

**Bẫy 3 — Rỗng, không có cặp.** Trả 0, list rỗng, và dòng `không có cách ghép`.

**Bẫy 4 — Thứ tự và dữ liệu gốc.** `distinct_combos` trả list đã xếp tăng dần theo giá nhỏ; list `prices` không bị đổi thứ tự.

**Bẫy 5 — Dữ liệu lớn.** 200.000 giá với rất nhiều giá lặp: cả hai hàm xong trong **2 giây**; kết quả đếm có thể lên tới hàng chục triệu.

**Kịch bản chạy thử.** Chạy `python dem_cach_ghep.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
Voucher 600: 6 cách ghép, 3 tổ hợp giá: 150 + 450, 200 + 400, 300 + 300
Voucher 450: 6 cách ghép, 1 tổ hợp giá: 150 + 300
Voucher 900: không có cách ghép
Voucher 999: không có cách ghép
Voucher 300: 1 cách ghép, 1 tổ hợp giá: 150 + 150
6 6 [(250, 250)]
0 [] 0 []
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ ba phần sau:

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của từng hàm trong trường hợp thường và trong từng bẫy.
- Thiết kế `count_pairs`: các bước (B1, B2, …), lưu đồ; bảng chạy tay trên `[300, 150, 450, 300, 200, 400, 300, 150]` với voucher 600, mỗi dòng ghi giá đang xét, giá cần tìm, số cặp cộng thêm và từ điển sau bước đó.
- Giải thích vì sao phải **tra trước, ghi sau**, và vì sao cộng thêm đúng bằng số lần giá cần tìm đã xuất hiện.
- Bảng Big-O thời gian và bộ nhớ phụ của ba hàm.
- Bộ dữ liệu thử: ít nhất 6 đầu vào phủ đủ 5 bẫy, ghi kết quả mong đợi và kết quả chạy thật.

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `dem_cach_ghep.py`. Không đổi tên, tham số, chuỗi thông báo; không dùng `collections` (kể cả `Counter`), `itertools`.
- Xử lý đủ 5 bẫy; `python dem_cach_ghep.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 7 test có sẵn.

**(3) Nghiên cứu mở rộng (viết vào mục cuối của `PHAN_TICH.md`, mức AI-1)**

- Trong `nghien_cuu.py`, viết `count_pairs_naive_two_pointers`: xếp list, dùng hai con trỏ của Lesson 02, mỗi lần gặp tổng đúng thì đếm 1 rồi thu cả hai đầu. Chạy trên kịch bản và trên bốn giá 250: kết quả lệch bao nhiêu so với vét cạn? Giải thích vì sao.
- Viết `count_pairs_two_pointers` đếm đúng khi có giá lặp (gợi ý hướng tìm hiểu: xử lý cả **khối** các giá bằng nhau ở mỗi đầu). Đối chiếu với vét cạn trên ít nhất 200 bộ ngẫu nhiên.
- Đo bằng `timeit` ba cách (vét cạn; bảng băm; xếp rồi hai con trỏ theo khối) với n = 1.000, 2.000, 4.000; ghi phiên bản Python và máy đo; nhận xét tỉ lệ khi n gấp đôi.
- Kết luận gửi nhóm: nên dùng cách nào cho bài toán đếm, cách nào khi bộ nhớ hạn chế. Ghi nguồn đã đọc.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session21_Ex19`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-21-ky-thuat-tren-cau-truc-tuyen-tinh/bai-19 rồi chép các tệp vào kho: `dem_cach_ghep.py`, `test_dem_cach_ghep.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `dem_cach_ghep.py`, tạo `nghien_cuu.py` cho phần nghiên cứu.
4. Mức AI của bài: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
