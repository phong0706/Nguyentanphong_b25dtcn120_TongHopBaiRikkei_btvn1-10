# Giá tham chiếu thấp thứ k cho người bán trên Lazada

### 1. Bối cảnh & Vấn đề

![Người bán cần biết món mình đăng rẻ hay đắt so với thị trường; hệ thống phải tìm giá thấp thứ k thật nhanh.](minh_hoa.png)

*Người bán cần biết món mình đăng rẻ hay đắt so với thị trường; hệ thống phải tìm giá thấp thứ k thật nhanh.*

Bạn là kỹ sư phần mềm trong nhóm định giá của Lazada.

Khi người bán đăng một món mới, trang đăng bán hiện **giá tham chiếu**: giá thấp thứ k của các món cùng danh mục, để người bán biết món của mình đang rẻ hay đắt so với thị trường. Bộ phận định giá thường dùng k = 3 (bỏ qua hai giá thấp nhất vì đó hay là giá xả kho). Một danh mục có tới vài nghìn món, và trang đăng bán được mở hàng trăm lần mỗi phút. Giá tham chiếu sai làm người bán đặt giá quá thấp và chịu lỗ, hoặc quá cao và không bán được hàng; giá tham chiếu chậm làm trang đăng bán bị treo.

Ví dụ với danh mục có 9 món giá `[259, 99, 149, 389, 129, 99, 459, 75, 199]` (nghìn đồng): giá thấp thứ 1 là 75, thứ 2 là 99, thứ 3 cũng là 99 (giá trùng vẫn tính là hai món), thứ 9 là 459.

Nhóm cần **hai giải pháp khác nhau** cho việc tìm giá thấp thứ k, đo, so sánh, rồi chọn một giải pháp cho trang đăng bán. Không dùng `sort()`, `sorted()`, `min()`, `max()`.

### 2. Yêu cầu nghiệp vụ

**2.1. `kth_cheapest_v1(prices, k)` và `kth_cheapest_v2(prices, k)`**: trả về giá thấp thứ k (k đếm từ 1, `1 <= k <= len(prices)`). Hai hàm cho **cùng kết quả** trên mọi đầu vào nhưng **khác nhau về cách làm**; cả hai **không sửa** `prices`.

**2.2. `reference_line(prices, k)`**: dòng hiển thị, dùng giải pháp bạn chọn. Kiểm tra theo thứ tự:

```plaintext
Không có sản phẩm
k phải từ 1 đến 9
Giá thấp thứ 3: 99 nghìn
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Giá trùng.** Hai món cùng 99 nghìn là hai món: k = 2 và k = 3 đều cho 99.

**Bẫy 2 — k ngoài khoảng.** `k = 0`, k âm, k lớn hơn số món: in `k phải từ 1 đến <số món>`, không báo lỗi Python.

**Bẫy 3 — Danh mục rỗng.** In `Không có sản phẩm` (kiểm tra trước k).

**Bẫy 4 — Không sửa dữ liệu.** Sau khi gọi bất kỳ hàm nào, list giá của danh mục giữ nguyên thứ tự.

**Bẫy 5 — Danh mục lớn.** 5.000 món, `reference_line(prices, 3)` gọi 100 lần liên tiếp phải xong trong **2 giây**. Một trong hai giải pháp tự nhiên sẽ không đạt; đo để biết là giải pháp nào.

**Kịch bản chạy thử.** Chạy `python gia_tham_chieu.py` phải in ra đúng (mỗi dòng đầu in thêm kết quả của hai giải pháp để đối chiếu):

```plaintext
Giá thấp thứ 1: 75 nghìn | 75 75
Giá thấp thứ 2: 99 nghìn | 99 99
Giá thấp thứ 3: 99 nghìn | 99 99
Giá thấp thứ 9: 459 nghìn | 459 459
k phải từ 1 đến 9
k phải từ 1 đến 9
Không có sản phẩm
List gốc: [259, 99, 149, 389, 129, 99, 459, 75, 199]
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ ba phần sau:

**(1) Đề xuất và phân tích nhiều giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của ba hàm: kiểu dữ liệu đầu vào, giá trị trả về trong trường hợp thường và trong từng bẫy.
- Đề xuất **ít nhất hai giải pháp** khác nhau, chỉ dùng kiến thức đã học. Với mỗi giải pháp: mô tả ý tưởng trong 2–3 câu, minh họa trên ví dụ ở mục 1, viết giải thuật từng bước (B1, B2, …).
- Đếm số phép so sánh của hai giải pháp bằng công thức theo n và k, rồi kiểm chứng bằng một biến đếm với n = 1.000, 2.000, 4.000 và k = 3 (dữ liệu ngẫu nhiên, hạt giống cố định). Đo thêm thời gian bằng `timeit`; ghi phiên bản Python và máy đo.
- So sánh các giải pháp theo bảng 5 tiêu chí: thời gian (Big-O), bộ nhớ phụ (Big-O), kết quả đo, độ dễ đọc và dễ bảo trì, mức phù hợp với bối cảnh (k nhỏ, gọi rất nhiều lần).
- Chọn giải pháp cho `reference_line` và nêu lý do dựa trên bảng so sánh. Khi nào lựa chọn của bạn sẽ không còn tốt (gợi ý: k gần bằng n, hoặc cần nhiều giá trị k cho cùng danh mục)?

**(2) Chạy tay**

- Với mỗi giải pháp, chạy tay ví dụ ở mục 1 với k = 3: ghi list làm việc sau mỗi lượt và số phép so sánh tới khi có kết quả.

**(3) Triển khai code**

- Viết thân các hàm trong `gia_tham_chieu.py`. Không đổi tên hàm, tham số, thông báo.
- Hai hàm `_v1`, `_v2` cho cùng kết quả nhưng khác nhau về cách làm; `reference_line` dùng giải pháp đã chọn.
- Không dùng `sort()`, `sorted()`, `min()`, `max()`.
- Xử lý đủ 5 bẫy; `python gia_tham_chieu.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 8 test có sẵn (các test về giải pháp chạy trên cả hai hàm `_v1`, `_v2`).
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích nêu ý tưởng và độ phức tạp ở đầu mỗi hàm.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session15_Ex13`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-15-sap-xep-co-ban/bai-13 rồi chép các tệp vào kho: `gia_tham_chieu.py`, `test_gia_tham_chieu.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `gia_tham_chieu.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
