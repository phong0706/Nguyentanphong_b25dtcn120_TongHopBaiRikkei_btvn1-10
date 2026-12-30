# Tổng tiền kỳ lưu trú khi giá phòng thay đổi trong ngày trên iVIVU

### 1. Bối cảnh & Vấn đề

![Mảng cộng dồn trả lời tổng bằng một phép trừ, nhưng mỗi lần khách sạn đổi giá thì phải sửa lại bao nhiêu ô?](minh_hoa.png)

*Mảng cộng dồn trả lời tổng bằng một phép trừ, nhưng mỗi lần khách sạn đổi giá thì phải sửa lại bao nhiêu ô?*

Bạn là kỹ sư phần mềm trong nhóm giá phòng của iVIVU, nền tảng đặt phòng khách sạn và tour trực tuyến.

Trang chi tiết khách sạn hiển thị **tổng tiền của kỳ lưu trú** ngay khi khách đổi ngày nhận hoặc trả phòng. Với bảng giá theo đêm của cả năm, nhóm đã dùng **mảng cộng dồn** (Lesson 04): dựng một lần, mỗi câu hỏi tổng chỉ là một phép trừ. Vấn đề mới xuất hiện ở các khách sạn dùng **giá linh hoạt**: quản lý khách sạn đổi giá một đêm bất kỳ nhiều lần trong ngày. Một bạn trong nhóm đề xuất "cứ đổi giá là dựng lại cả mảng cộng dồn"; bạn khác nói "bỏ mảng cộng dồn, cộng trực tiếp cho lành".

Trưởng nhóm giao bạn cài cách **sửa mảng cộng dồn tại chỗ** khi một giá đổi, đếm xem mỗi lần đổi giá phải sửa bao nhiêu ô, rồi dùng số đo để trả lời: với tỉ lệ đổi giá nào thì mảng cộng dồn còn đáng dùng.

### 2. Yêu cầu nghiệp vụ

Các đêm được đánh số từ 0. Giá tính bằng nghìn đồng, luôn là số nguyên dương.

**2.1. `build_prefix(prices)`**: mảng cộng dồn có số 0 ở đầu.

**2.2. `range_sum(prefix, lo, hi)`**: tổng giá từ đêm `lo` đến đêm `hi` (tính cả hai đầu) bằng **một phép trừ**; khoảng không hợp lệ trả `None`.

**2.3. `update_price(prices, prefix, night, new_price)`**: đổi giá một đêm, sửa `prices` và `prefix` **tại chỗ**; chỉ sửa các ô của `prefix` bị ảnh hưởng. Trả **số ô `prefix` đã sửa**; yêu cầu không hợp lệ hoặc giá không đổi thì trả 0 và không sửa gì.

**2.4. `answer_requests(prices, requests)`**: xử lý lần lượt danh sách yêu cầu trên một **bản sao** của `prices`. Mỗi yêu cầu là một tuple: `("sum", lo, hi)` cho kết quả như `range_sum`; `("set", night, price)` cho kết quả là số ô đã sửa; loại khác cho `None`. Trả `(danh sách kết quả, tổng số ô prefix đã sửa)`.

**2.5. `answer_requests_brute(prices, requests)`**: bản đối chiếu không dùng mảng cộng dồn ("sum" cộng trực tiếp; "set" cho 1 nếu đổi được, 0 nếu không). Trả danh sách kết quả.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Khoảng không hợp lệ.** `lo > hi`, `lo < 0`, `hi` vượt đêm cuối, bảng giá rỗng: `None`.

**Bẫy 2 — Sửa đúng phần bị ảnh hưởng.** Đổi giá đêm 3 trong bảng 7 đêm phải sửa đúng 4 ô; đổi giá đêm cuối sửa 1 ô; đổi giá đêm 0 sửa cả 7 ô. Sau mỗi lần đổi, `prefix` phải bằng đúng `build_prefix(prices)`.

**Bẫy 3 — Cập nhật không hợp lệ.** Đêm ngoài bảng giá, giá bằng 0 hoặc âm, giá mới bằng giá cũ: trả 0, không ô nào đổi.

**Bẫy 4 — Không đổi dữ liệu của người gọi.** `answer_requests` làm việc trên bản sao; list `prices` truyền vào giữ nguyên. Ngược lại `update_price` phải sửa đúng hai list được truyền, không tạo list mới.

**Bẫy 5 — Dữ liệu lớn.** 200.000 đêm (nhiều loại phòng nối nhau) và 200.000 câu hỏi tổng trải gần hết bảng: xong trong **2 giây**.

**Kịch bản chạy thử.** Chạy `python gia_thay_doi.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
[0, 850, 1700, 2620, 3720, 4970, 6220, 7120]
3270 7120 None None
([3270, 4, 3470, 1, 7370, 0, 0, 950], 5)
[3270, 1, 3470, 1, 7370, 0, 0, 950]
[850, 850, 920, 1100, 1250, 1250, 900]
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ ba phần sau:

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của từng hàm trong trường hợp thường và trong từng bẫy.
- Thiết kế `update_price`: các bước (B1, B2, …), lưu đồ; bảng chạy tay mảng cộng dồn trước và sau yêu cầu `("set", 3, 1300)` trên kịch bản, đánh dấu các ô đổi.
- Giải thích vì sao đổi giá đêm `night` thì các ô từ `night + 1` trở đi đều đổi cùng một lượng, và các ô trước đó giữ nguyên.
- Bảng Big-O của "sum" và "set" theo hai cách (cộng dồn, cộng trực tiếp), trường hợp tốt nhất và xấu nhất của "set".
- Bộ dữ liệu thử: ít nhất 6 đầu vào phủ đủ 5 bẫy, ghi kết quả mong đợi và kết quả chạy thật.

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `gia_thay_doi.py`. Không đổi tên, tham số; không dùng `itertools`, NumPy.
- Xử lý đủ 5 bẫy; `python gia_thay_doi.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 7 test có sẵn.

**(3) Nghiên cứu mở rộng (viết vào mục cuối của `PHAN_TICH.md`, mức AI-1)**

- Tạo `nghien_cuu.py`: bảng 20.000 đêm, 2.000 yêu cầu sinh ngẫu nhiên với tỉ lệ "set" lần lượt 0%, 1%, 10%, 50%, 90%, làm với hai độ rộng câu hỏi tổng (10 đêm và 1.000 đêm). Đo bằng `timeit` thời gian của `answer_requests` và `answer_requests_brute`; ghi tổng số ô đã sửa. Ghi phiên bản Python và máy đo.
- Lập bảng và chỉ ra **điểm hòa vốn**: với mỗi độ rộng, từ tỉ lệ cập nhật nào thì cộng trực tiếp nhanh hơn mảng cộng dồn? Giải thích bằng số ô phải sửa trung bình mỗi lần cập nhật.
- So sánh với đề xuất "đổi giá là dựng lại cả mảng": cách sửa tại chỗ tiết kiệm được bao nhiêu trong trường hợp trung bình, và trong trường hợp xấu nhất?
- Tìm hiểu và nêu **tên** một cấu trúc dữ liệu cho cả "sum" và "set" đều nhanh hơn O(n) (không cần cài), kèm một câu về ý tưởng và nguồn đã đọc.
- Kết luận gửi nhóm: khách sạn loại nào nên dùng cách nào.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session21_Ex18`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-21-ky-thuat-tren-cau-truc-tuyen-tinh/bai-18 rồi chép các tệp vào kho: `gia_thay_doi.py`, `test_gia_thay_doi.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `gia_thay_doi.py`, tạo `nghien_cuu.py` cho phần nghiên cứu.
4. Mức AI của bài: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
