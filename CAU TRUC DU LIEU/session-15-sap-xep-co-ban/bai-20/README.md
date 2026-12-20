# Xếp chuỗi đơn chờ đóng gói trên danh sách liên kết ở kho Lazada

### 1. Bối cảnh & Vấn đề

![Đơn chờ đóng gói nằm trong một danh sách liên kết dùng chung; kỹ sư phải xếp lại theo giờ hẹn mà không tạo nút mới.](minh_hoa.png)

*Đơn chờ đóng gói nằm trong một danh sách liên kết dùng chung; kỹ sư phải xếp lại theo giờ hẹn mà không tạo nút mới.*

Bạn là kỹ sư phần mềm trong nhóm vận hành kho của Lazada.

Ở khu đóng gói, các đơn chờ được giữ trong một **danh sách liên kết đơn** (Session 07): mỗi nút là một đơn gồm mã và **thời gian hẹn giao** (phút tính từ đầu ca), nút mới được nối vào cuối chuỗi. Lớp `OrderChain` với `add`, `lines` đã có sẵn và đang chạy ổn định; cả kho dùng chung chuỗi này nên **không được chuyển sang list** hay tạo nút mới: chỉ được **nối lại** các nút đang có.

Đầu mỗi đợt đóng gói, chuỗi phải được xếp theo thời gian hẹn tăng dần. Đơn cùng thời gian hẹn **giữ thứ tự đã nhận** (đơn đến trước được đóng trước). Phần lớn thời gian chuỗi **đã gần xếp xong**: chỉ vài đơn mới chen vào.

Bạn phụ trách trọn tính năng: viết `sort_by_time` theo ý tưởng Insertion sort (Lesson 03) nhưng trên danh sách liên kết, nơi không thể đi lùi từ nút sau về nút trước như trên list. Hàm trả về **số phép so sánh thời gian** hai nút để nhóm hạ tầng theo dõi. Không dùng list, `sort()`, `sorted()` trong `sort_by_time`.

### 2. Yêu cầu nghiệp vụ

**2.1. `sort_by_time()`**: xếp lại chuỗi theo phút tăng dần bằng cách nối lại các nút; cùng phút giữ thứ tự cũ; `head`, `tail`, `size` phải đúng sau khi xếp; trả về số phép so sánh thời gian hai nút. Chuỗi rỗng hoặc một nút: 0 phép so sánh.

Ví dụ: chuỗi `LZ101 (30)`, `LZ102 (10)`, `LZ103 (45)`, `LZ104 (10)`, `LZ105 (20)` sau khi xếp là `LZ102`, `LZ104`, `LZ105`, `LZ101`, `LZ103`.

Yêu cầu hiệu năng: chuỗi đã xếp n nút chỉ được tốn **n − 1** phép so sánh; chuỗi gần xếp xong phải gần O(n).

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Cùng thời gian hẹn.** `LZ102` và `LZ104` cùng 10 phút: `LZ102` (nhận trước) đứng trước.

**Bẫy 2 — `tail` sau khi xếp.** Thêm `LZ106` sau khi xếp phải nối vào **cuối thật** của chuỗi đã xếp; chuỗi không được có nút treo hay vòng lặp.

**Bẫy 3 — Không tạo nút mới.** Tập các nút (theo `id`) trước và sau khi xếp phải trùng nhau.

**Bẫy 4 — Chuỗi rỗng, một nút, đã xếp.** Rỗng: `head`, `tail` vẫn là `None`; đã xếp 4 nút: đúng 3 phép so sánh.

**Bẫy 5 — 3.001 nút gần xếp xong.** Chuỗi 3.000 nút đã xếp, thêm một nút chen vào giữa ở cuối: xếp xong dưới 0,5 giây và dưới 10.000 phép so sánh. Chèn bằng cách luôn đi từ đầu chuỗi sẽ không đạt.

**Kịch bản chạy thử.** Chạy `python chuoi_don.py` phải in ra đúng:

```plaintext
LZ102 (10 phút) -> LZ104 (10 phút) -> LZ105 (20 phút) -> LZ101 (30 phút) -> LZ103 (45 phút)
Thêm LZ106 sau khi xếp: LZ106 (5 phút) | số đơn: 6
Xếp lại: LZ106 (5 phút) | cuối: LZ103
Chuỗi rỗng: 0 [] None
Chuỗi 5 đơn đã xếp: 4 phép so sánh
```

### 4. Yêu cầu

Bạn phụ trách trọn tính năng và phải thực hiện đủ ba phần:

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của `sort_by_time` trong trường hợp thường và trong từng bẫy.
- Thiết kế: trên danh sách liên kết đơn không đi lùi được, phần "dịch sang phải rồi đặt vào ô trống" của Insertion sort trở thành gì? Giải thuật từng bước (B1, B2, …) và lưu đồ.
- Vì sao chèn bằng cách luôn đi từ đầu chuỗi làm chuỗi đã xếp tốn n(n − 1)/2 phép so sánh? Bạn làm gì để đạt n − 1?
- Chạy tay ví dụ ở mục 2: vẽ chuỗi đã xếp sau khi lấy từng nút, ghi số phép so sánh.
- Bộ dữ liệu thử: bảng ít nhất 6 đầu vào phủ đủ 5 bẫy, mỗi dòng ghi kết quả mong đợi và kết quả chạy thật.
- Độ phức tạp thời gian (tốt nhất, xấu nhất) và bộ nhớ phụ của `sort_by_time`.

**(2) Triển khai code**

- Viết thân `sort_by_time` trong `chuoi_don.py`. Không đổi tên, tham số; lớp `Node`, các phương thức ghi "Có sẵn" giữ nguyên; được thêm hàm phụ.
- Không dùng list, `sort()`, `sorted()`; không tạo nút mới.
- Xử lý đủ 5 bẫy; `python chuoi_don.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 5 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở chỗ nối lại con trỏ.

**(3) Nghiên cứu mở rộng (viết vào mục cuối của `PHAN_TICH.md`, mức AI-1)**

- Tìm hiểu cách sắp xếp danh sách liên kết thường dùng trong thực tế (gợi ý: tìm "sort linked list"; Session 17 học một thuật toán hợp với danh sách liên kết). Vì sao chúng tránh truy cập theo chỉ số?
- Tạo `nghien_cuu.py`: so cách của bạn với cách "chép các nút ra list, `sorted(..., key=...)`, nối lại" trên 3.000 nút gần xếp xong và 3.000 nút xáo trộn, đo bằng `timeit`; ước lượng bộ nhớ phụ của hai cách.
- Kết luận gửi nhóm: khi nào giữ cách nối lại nút, khi nào chấp nhận chép ra list. Ghi nguồn đã đọc.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session15_Ex20`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-15-sap-xep-co-ban/bai-20 rồi chép các tệp vào kho: `chuoi_don.py`, `test_chuoi_don.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `chuoi_don.py`, tạo `nghien_cuu.py` cho phần nghiên cứu.
4. Mức AI của bài: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
