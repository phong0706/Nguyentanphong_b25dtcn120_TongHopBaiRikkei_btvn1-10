# Bộ lọc "Sắp xếp theo" nhiều tiêu chí trên ứng dụng FUTA

### 1. Bối cảnh & Vấn đề

![Khách chọn "giá tăng" rồi "giờ muộn"; kết quả phải đúng cả hai tiêu chí, kể cả khi tiêu chí giảm dần là chuỗi.](minh_hoa.png)

*Khách chọn "giá tăng" rồi "giờ muộn"; kết quả phải đúng cả hai tiêu chí, kể cả khi tiêu chí giảm dần là chuỗi.*

Bạn là kỹ sư phần mềm trong nhóm tìm chuyến của ứng dụng FUTA Bus Lines (xe Phương Trang), phụ trách trọn tính năng **"Sắp xếp theo" nhiều tiêu chí**.

Khách được chọn một list tiêu chí theo thứ tự ưu tiên, ví dụ `["giá tăng", "giờ muộn"]`: xếp theo giá tăng dần, cùng giá thì chuyến **muộn hơn** trước (khách muốn đi sát giờ tan làm). Mỗi chuyến là một dict `{"code", "time", "price", "rating", "seats"}`; giờ dạng `"HH:MM"`. Sáu tiêu chí có trong `CRITERIA` (có sẵn): giá tăng, giá giảm, giờ sớm, giờ muộn, đánh giá cao, nhiều ghế trống. Bằng nhau ở **mọi** tiêu chí đã chọn thì mã chuyến tăng dần; không chọn tiêu chí nào thì xếp theo mã.

Điểm khó: `giờ muộn` là **chuỗi giảm dần**, không đổi dấu được để ghép vào một khóa tuple. Nhóm dùng `sorted` (Lesson 04) và **tính ổn định** để xếp nhiều lượt. Dữ liệu từ nhiều nhà xe liên kết có chuyến thiếu trường, phải bỏ ra và báo lại.

### 2. Yêu cầu nghiệp vụ

**2.1. `check_criteria(criteria)`**: chuẩn hóa từng tiêu chí bằng `normalize` (có sẵn); tiêu chí lặp lại đúng tên thì bỏ, giữ lần đầu; trả list tên chuẩn hóa, hoặc thông báo lỗi **đầu tiên** gặp phải:

```plaintext
Tiêu chí không hợp lệ: mới nhất
Tiêu chí mâu thuẫn: giờ muộn
```

Hai tiêu chí cùng trường nhưng ngược chiều (giờ sớm và giờ muộn) là mâu thuẫn.

**2.2. `sort_trips(trips, criteria)`**: tiêu chí lỗi thì trả đúng thông báo của 2.1. Ngược lại trả tuple `(list mã chuyến đã xếp, list dòng bỏ qua)`; chuyến thiếu trường bị loại, dòng bỏ qua ghi trường thiếu **đầu tiên** theo thứ tự `code, time, price, rating, seats`, mã thiếu thì in `?`:

```plaintext
Bỏ qua FT112: thiếu trường rating
Bỏ qua ?: thiếu trường code
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Chiều giảm của chuỗi.** `["giá tăng", "giờ muộn"]`: ba chuyến 250 nghìn phải là FT110 (10:00), FT103 (09:15), FT101 (05:30).

**Bẫy 2 — Tiêu chí lặp, sai, mâu thuẫn.** `[" GIÁ TĂNG", "giá tăng", "giờ sớm"]` thành `["giá tăng", "giờ sớm"]`; tiêu chí sai hoặc mâu thuẫn trả thông báo, không xếp gì.

**Bẫy 3 — Bằng nhau ở mọi tiêu chí.** Chỉ chọn `nhiều ghế trống`: ba chuyến 12 ghế xếp theo mã FT101, FT108, FT110. List tiêu chí rỗng: xếp theo mã.

**Bẫy 4 — Thiếu trường.** Chuyến thiếu trường không có trong kết quả, có dòng bỏ qua theo thứ tự xuất hiện; list chuyến vào không bị sửa.

**Bẫy 5 — Dữ liệu lớn.** 20.000 chuyến, ba tiêu chí, xong trong **2 giây**.

**Kịch bản chạy thử.** Chạy `python bo_loc_chuyen.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
['giá tăng', 'giờ muộn'] -> (['FT110', 'FT103', 'FT101', 'FT105', 'FT108', 'FT102'], ['Bỏ qua FT112: thiếu trường rating'])
[' Đánh giá cao', 'giá tăng'] -> (['FT108', 'FT101', 'FT110', 'FT102', 'FT103', 'FT105'], ['Bỏ qua FT112: thiếu trường rating'])
['nhiều ghế trống'] -> (['FT102', 'FT101', 'FT108', 'FT110', 'FT105', 'FT103'], ['Bỏ qua FT112: thiếu trường rating'])
[] -> (['FT101', 'FT102', 'FT103', 'FT105', 'FT108', 'FT110'], ['Bỏ qua FT112: thiếu trường rating'])
Tiêu chí mâu thuẫn: giá giảm | Tiêu chí không hợp lệ: rẻ
```

### 4. Yêu cầu

Bạn phụ trách trọn tính năng và phải thực hiện đủ ba phần:

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của hai hàm, trong trường hợp thường và trong từng bẫy.
- Thiết kế cách xếp theo một list tiêu chí bất kỳ: thứ tự các lượt, lượt cuối cùng là tiêu chí nào, vì sao tính ổn định bảo đảm kết quả đúng. Vẽ lưu đồ.
- Chạy tay `["giá tăng", "giờ muộn"]` trên sáu chuyến hợp lệ của kịch bản: ghi list sau mỗi lượt.
- Bộ dữ liệu thử: bảng ít nhất 6 đầu vào phủ đủ 5 bẫy, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật.
- Độ phức tạp theo n chuyến và c tiêu chí: Big-O thời gian và bộ nhớ phụ.

**(2) Triển khai code**

- Viết thân các hàm trong `bo_loc_chuyen.py`. Không đổi tên, tham số, thông báo; `CRITERIA`, `FIELDS`, `normalize` giữ nguyên; được thêm hàm phụ.
- Dùng `sorted` (được dùng `key`, `reverse`); không tự viết thuật toán sắp xếp; không sửa list chuyến vào.
- Xử lý đủ 5 bẫy; `python bo_loc_chuyen.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 6 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở chỗ quyết định thứ tự các lượt.

**(3) Nghiên cứu mở rộng (viết vào mục cuối của `PHAN_TICH.md`, mức AI-1)**

- Tìm hiểu `functools.cmp_to_key` và `operator.itemgetter` (thư viện chuẩn Python): làm sao một **hàm so sánh hai chuyến** thay được nhiều lượt `sorted`, và `itemgetter` giúp gì khi khóa là các trường của dict?
- Tạo `nghien_cuu.py`: viết lại bộ lọc cho tiêu chí `["đánh giá cao", "giờ muộn", "giá tăng"]` bằng **một** lượt `sorted(key=cmp_to_key(...))`; kiểm tra cùng kết quả với hàm của bạn trên 20.000 chuyến; đo hai cách bằng `timeit`.
- Kết luận gửi nhóm: khi nào dùng nhiều lượt, khi nào dùng hàm so sánh. Ghi nguồn đã đọc.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session17_Ex17`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-17-merge-sort-va-sap-xep-trong-python/bai-17 rồi chép các tệp vào kho: `bo_loc_chuyen.py`, `test_bo_loc_chuyen.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `bo_loc_chuyen.py`, tạo `nghien_cuu.py` cho phần nghiên cứu.
4. Mức AI của bài: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
