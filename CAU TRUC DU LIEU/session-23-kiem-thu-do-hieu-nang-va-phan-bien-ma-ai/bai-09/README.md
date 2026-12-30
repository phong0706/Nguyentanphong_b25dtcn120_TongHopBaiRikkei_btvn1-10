# Viết bảng test đủ mạnh cho hàm lọc hàng sắp hết trên KiotViet

### 1. Bối cảnh & Vấn đề

![Bảng test hai dòng của đồng nghiệp để lọt cả bốn bản lỗi; bạn viết công cụ đánh giá bảng và một bảng test mới.](minh_hoa.png)

*Bảng test hai dòng của đồng nghiệp để lọt cả bốn bản lỗi; bạn viết công cụ đánh giá bảng và một bảng test mới.*

Bạn là kỹ sư phần mềm trong nhóm kiểm thử của KiotViet, phần mềm quản lý bán hàng cho cửa hàng bán lẻ.

Màn hình "Hàng sắp hết" gọi `low_stock(stock, threshold)`: `stock` là list các bộ `(mã hàng, số tồn)` theo thứ tự nhập, hàm trả list **mã hàng có tồn nhỏ hơn ngưỡng**, xếp theo mã tăng dần. Hàng tồn 0 (hết hẳn) cũng phải có mặt. Hàm đã viết đúng, nhưng bảng test của một đồng nghiệp chỉ có hai dòng "bình thường", nên bốn bản viết lại còn lỗi (`low_stock_v1` đến `low_stock_v4`, có sẵn trong tệp) đều lọt qua. Trưởng nhóm giao bạn hai việc: viết **công cụ đánh giá một bảng test** theo năm nhóm biên của Lesson 01, và viết **một bảng test đủ mạnh**.

Nhắc lại kiến thức (Lesson 01):

- Dữ liệu làm lộ lỗi thường thuộc năm nhóm biên: rỗng, một phần tử, có phần tử trùng, đã xếp hoặc đảo ngược, phần tử không tồn tại. Viết test cho một hàm mới thì đi qua cả năm nhóm.
- Mỗi dòng của bảng test là một test riêng: một dòng không đạt hoặc làm hàm báo lỗi không được che các dòng sau.
- Bảng test "xanh" với hàm đúng chưa nói lên điều gì. Bảng tốt là bảng **chuyển sang đỏ** khi hàm bị viết sai, nên cách thử một bảng test là chạy nó trên các bản lỗi.
- Giá trị nằm **đúng trên ngưỡng** (ở đây: số tồn bằng `threshold`) là nơi các lỗi nhầm `<` với `<=` lộ ra.

### 2. Yêu cầu nghiệp vụ

Mỗi dòng của bảng có dạng `((stock, threshold), expected)`.

**2.1. `groups_of(case)`**: list tên các nhóm biên mà dòng thuộc về, theo thứ tự của `GROUPS`:

- `rỗng`: `stock` rỗng.
- `một phần tử`: `stock` có đúng một dòng.
- `có trùng`: có hai dòng cùng **số tồn**.
- `đã xếp hoặc đảo ngược`: `stock` có từ hai dòng và các mã đang xếp tăng dần hoặc giảm dần.
- `không tồn tại`: `stock` khác rỗng nhưng `expected` rỗng (không mã nào dưới ngưỡng).

**2.2. `missing_groups(cases)`**: các nhóm chưa có dòng nào, theo thứ tự của `GROUPS`.

**2.3. `first_kill(cases, func)`**: số thứ tự (từ 1) của dòng đầu tiên làm `func` trả khác `expected` **hoặc báo lỗi**; không có thì `None`. Hàm đang thử nhận **bản sao** của `stock`.

**2.4. `table_report(cases, reference, buggy)`**: các dòng đánh giá đúng mẫu ở kịch bản chạy thử.

**2.5. Bảng `CASES`** của bạn: từ 5 đến 8 dòng, đúng với `low_stock`, đủ năm nhóm biên, bắt được cả bốn bản lỗi.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Một dòng thuộc nhiều nhóm.** `[("C", 6), ("B", 6), ("A", 6)]` với ngưỡng 5 thuộc ba nhóm cùng lúc. Một dòng có thể không thuộc nhóm nào.

**Bẫy 2 — Hàm đang thử báo lỗi.** Bản lỗi 3 dừng vì `ValueError` khi `stock` rỗng. Với `first_kill`, đó là một dòng bắt được lỗi, không phải lý do để công cụ dừng.

**Bẫy 3 — Hàm đang thử sửa dữ liệu.** Một hàm xóa sạch `stock` không được làm hỏng bảng test.

**Bẫy 4 — Kết quả mong đợi ghi sai.** Bảng có dòng sai với chính `low_stock` thì dòng đầu của báo cáo ghi `sai ở dòng k`; bảng như vậy không dùng được.

**Bẫy 5 — Đủ nhóm chưa chắc đủ mạnh.** Bảng có thể đủ năm nhóm mà vẫn để lọt bản lỗi 1 (nhầm `<` với `<=`) nếu không dòng nào có số tồn **đúng bằng ngưỡng**, hoặc lọt bản lỗi 4 nếu không có hàng tồn 0. Hãy tự tìm dữ liệu làm lộ từng bản lỗi.

**Kịch bản chạy thử.** Chạy `python bang_test_ton_kho.py` phải in ra (phần "Bảng của bạn" có thể khác số dòng, nhưng không được có `LỌT` hay nhóm còn thiếu):

```plaintext
Bảng của đồng nghiệp:
  2 dòng, bản đúng: đạt cả
  nhóm còn thiếu: rỗng, một phần tử, có trùng, không tồn tại
  bản lỗi 1: LỌT
  bản lỗi 2: LỌT
  bản lỗi 3: LỌT
  bản lỗi 4: LỌT
Bảng của bạn:
  5 dòng, bản đúng: đạt cả
  nhóm còn thiếu: không
  bản lỗi 1: bị bắt ở dòng 3
  bản lỗi 2: bị bắt ở dòng 4
  bản lỗi 3: bị bắt ở dòng 1
  bản lỗi 4: bị bắt ở dòng 4
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của bốn hàm trong trường hợp thường và trong từng bẫy.
- Đọc bốn bản lỗi: với mỗi bản, chỉ ra dòng lệnh sai, lỗi thuộc nhóm biên nào, và **dữ liệu nhỏ nhất** làm lộ lỗi.
- Thiết kế bảng `CASES`: bảng ghi từng dòng, nhóm biên của nó, bản lỗi nó bắt được, kết quả mong đợi tính tay.
- Giải thuật `first_kill` từng bước (B1, B2, …) và lưu đồ.

**(2) Triển khai code**

- Viết thân bốn hàm còn trống và điền bảng `CASES` trong `bang_test_ton_kho.py`. Không đổi tên, tham số, chuỗi thông báo; không sửa các hàm ghi "Có sẵn" và bảng `WEAK`.
- Xử lý đủ 5 bẫy; `pytest -q` xanh cả 9 test có sẵn.
- Mã sạch, tên biến theo snake_case, có chú thích ở từng dòng của `CASES` (dòng thuộc nhóm nào, bắt bản lỗi nào).

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session23_Ex09`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-23-kiem-thu-do-hieu-nang-va-phan-bien-ma-ai/bai-09 rồi chép các tệp vào kho: `bang_test_ton_kho.py`, `test_bang_test_ton_kho.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `bang_test_ton_kho.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
