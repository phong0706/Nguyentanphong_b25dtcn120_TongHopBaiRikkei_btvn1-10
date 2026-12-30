# Đối chiếu hai cách đếm cặp hóa đơn nhận phiếu quà tặng trên KiotViet

### 1. Bối cảnh & Vấn đề

![Bản đếm nhanh của đồng nghiệp ra số phiếu nhiều hơn thực tế; bạn viết lại và dựng phép đối chiếu với vét cạn.](minh_hoa.png)

*Bản đếm nhanh của đồng nghiệp ra số phiếu nhiều hơn thực tế; bạn viết lại và dựng phép đối chiếu với vét cạn.*

Bạn là kỹ sư phần mềm trong nhóm khuyến mãi của KiotViet, phần mềm quản lý bán hàng cho cửa hàng bán lẻ.

Cửa hàng phát **phiếu quà tặng** cho khách có hai hóa đơn trong ngày cộng lại **bằng đúng** một mức (nghìn đồng). Để dự trù số phiếu, màn hình báo cáo cần **số cặp hóa đơn** có tổng bằng mức đó. Lời giải vét cạn thử mọi cặp quá chậm với 200.000 hóa đơn của một chuỗi cửa hàng, nên nhóm viết bản một lượt duyệt bằng từ điển (Session 21). Một đồng nghiệp đã viết thử `count_pairs_v1`; bạn được giao viết lại cho đúng và dựng **phép đối chiếu** (Lesson 02) để chứng minh bản mới khớp với vét cạn.

Nhắc lại kiến thức (Lesson 02 và Session 21):

- Kiểm thử đối chiếu chạy hàm cần kiểm tra và một lời giải vét cạn **chắc chắn đúng** trên cùng nhiều bộ dữ liệu ngẫu nhiên nhỏ, rồi so hai kết quả. Chỉ cần một bộ làm hai hàm khác nhau là đủ kết luận có lỗi.
- Dữ liệu sinh bằng `random.Random(seed)`: hạt giống cố định thì lần chạy sau sinh lại đúng các bộ đó, nên bộ sai tái hiện được sau khi sửa mã. Mọi số ngẫu nhiên phải lấy từ cùng một `rng`.
- Danh sách ngắn và khoảng giá trị hẹp làm phần tử trùng và các trường hợp biên xuất hiện thường xuyên.
- Bảng băm duyệt một lượt (Session 21): tại mỗi phần tử, **tra trước** số còn thiếu trong từ điển, **ghi sau** phần tử đang xét. Ghi trước thì một phần tử có thể tự ghép với chính nó.
- Khi cần **đếm** số cặp chứ không chỉ tìm một cặp, từ điển phải ghi **số lần** đã gặp của mỗi giá trị, không chỉ ghi "đã gặp".
- Bộ sai tìm được nên thu nhỏ rồi thêm vào bảng test biên.

### 2. Yêu cầu nghiệp vụ

**2.1. `count_pairs_brute(amounts, target)`**: vét cạn, số cặp vị trí `(i, j)` với `i < j` và tổng hai giá trị bằng `target`. Đây là bản đối chứng.

**2.2. `count_pairs_fast(amounts, target)`**: duyệt một lượt, từ điển ghi **số lần đã gặp** của từng giá trị; kết quả luôn bằng vét cạn.

**2.3. `random_case(rng)`**: sinh `(amounts, target)` chỉ từ `rng`, theo đúng thứ tự: số hóa đơn từ 0 đến 7; từng giá trị từ 0 đến 5; `target` từ 0 đến 10.

**2.4. `make_cases(seed, count)`**: `count` bộ sinh từ `random.Random(seed)`.

**2.5. `compare(fast, brute, cases)`**: `(số thứ tự từ 1, bộ dữ liệu)` của bộ đầu tiên làm hai hàm khác nhau, hoặc `None`. Mỗi hàm nhận một **bản sao** của danh sách.

**2.6. `summary(fast, brute, seed, count)`**: một dòng tổng kết đúng mẫu ở kịch bản chạy thử.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Nhiều hóa đơn cùng giá trị.** `[50, 30, 50, 20, 50]` với mức 100 có **3** cặp (ba hóa đơn 50 ghép đôi một); `[30, 70, 30, 70]` có 4 cặp.

**Bẫy 2 — Ghép với chính nó.** Một hóa đơn 50 không tạo thành cặp với mức 100. Đây là chỗ `count_pairs_v1` sai.

**Bẫy 3 — Rỗng, một hóa đơn, mức không đạt được.** Kết quả 0, không báo lỗi. Bốn hóa đơn 0 đồng với mức 0 có 6 cặp.

**Bẫy 4 — Dữ liệu thử lặp lại được.** Cùng `seed` phải cho cùng các bộ, không phụ thuộc trạng thái `random` của module. Hàm đang thử có thể sửa danh sách; bảng `cases` phải còn nguyên.

**Bẫy 5 — Dữ liệu lớn.** 200.000 hóa đơn: `count_pairs_fast` xong trong **2 giây**.

**Kịch bản chạy thử.** Chạy `python doi_chieu_dem_cap.py` phải in ra đúng:

```plaintext
3 3
4 4
[([0, 0, 4, 2], 6), ([4, 2, 1, 5, 1, 2], 7)]
hạt giống 23, 200 bộ: sai 45 bộ, đầu tiên là bộ số 8: ([1, 5, 3, 4, 3, 5, 5], 2), hàm nhanh trả 1, vét cạn trả 0
hạt giống 23, 200 bộ: khớp cả
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của sáu hàm trong trường hợp thường và trong từng bẫy.
- Giải thuật `count_pairs_fast` từng bước (B1, B2, …) và lưu đồ; chạy tay với `[50, 30, 50, 20, 50]`, mức 100, ghi từ điển và biến đếm sau từng bước.
- Đọc `count_pairs_v1`: chỉ ra dòng sai; lấy bộ sai đầu tiên của kịch bản, **thu nhỏ bằng tay** tới bộ ngắn nhất còn làm lộ lỗi và ghi kết quả của hai hàm trên bộ đó.
- Giải thích vì sao chọn danh sách ngắn và giá trị từ 0 đến 5 để đối chiếu; điều gì xảy ra nếu giá trị lấy từ 0 đến 1.000.000.
- Độ phức tạp thời gian và bộ nhớ phụ của hai hàm đếm.

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `doi_chieu_dem_cap.py`. Không đổi tên, tham số, chuỗi thông báo; không sửa `count_pairs_v1`; không dùng `collections`.
- Xử lý đủ 5 bẫy; `python doi_chieu_dem_cap.py` in đúng kịch bản; `pytest -q` xanh cả 15 test có sẵn.
- Mã sạch, tên biến theo snake_case, có chú thích ở chỗ tra và chỗ ghi từ điển.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session23_Ex10`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-23-kiem-thu-do-hieu-nang-va-phan-bien-ma-ai/bai-10 rồi chép các tệp vào kho: `doi_chieu_dem_cap.py`, `test_doi_chieu_dem_cap.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `doi_chieu_dem_cap.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
