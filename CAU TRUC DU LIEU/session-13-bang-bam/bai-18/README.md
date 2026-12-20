# Chặn yêu cầu đặt xe dồn dập trên máy chủ Xanh SM

### 1. Bối cảnh & Vấn đề

![Vài trăm tài khoản gửi yêu cầu liên tục đủ làm chậm cả thành phố; mỗi khách chỉ được gửi số yêu cầu giới hạn trong một khung thời gian.](minh_hoa.png)

*Vài trăm tài khoản gửi yêu cầu liên tục đủ làm chậm cả thành phố; mỗi khách chỉ được gửi số yêu cầu giới hạn trong một khung thời gian.*

Một số tài khoản trên ứng dụng Xanh SM gửi **yêu cầu đặt xe dồn dập**: công cụ tự động đặt rồi hủy để giữ chỗ tài xế, hoặc ứng dụng lỗi gửi lại liên tục. Mỗi yêu cầu làm hệ thống tìm tài xế và gửi thông báo, nên vài trăm tài khoản như vậy đủ làm chậm cả thành phố.

Nhóm bảo mật đặt quy tắc **giới hạn tần suất**: trong mọi khung `window` giây liên tiếp, mỗi khách được gửi tối đa `limit` yêu cầu **được nhận**. Cụ thể, tại giây `t`, đếm các yêu cầu đã **được nhận** của khách đó ở thời điểm `s` với `t - s < window`; nếu đã đủ `limit` thì từ chối. Yêu cầu bị từ chối **không** được tính vào lần đếm sau.

Yêu cầu đến theo thứ tự thời gian (giây, số nguyên, không giảm). Mã khách được chuẩn hóa (bỏ khoảng trắng hai đầu, chữ in hoa). Các khách được tính **riêng** với nhau. Mã khách trong bài là mã giả định.

Bạn được dùng `collections.deque` (Session 09) và `dict`, `set` (Session 13). Mỗi yêu cầu phải được xử lý trong thời gian trung bình O(1) khấu hao, không được duyệt lại toàn bộ lịch sử của khách.

### 2. Yêu cầu nghiệp vụ

**2.1. `RateLimiter(limit, window)`**: tham số nhỏ hơn 1 báo `ValueError("Giới hạn và khung thời gian phải từ 1 trở lên")`.

**2.2. `allow(customer, t)`**: `True` nếu nhận, `False` nếu từ chối. `t` nhỏ hơn thời điểm của lần gọi trước (của bất kỳ khách nào) báo `ValueError("Thời gian không tăng dần")`.

**2.3. `blocked_report(requests, limit, window)`**: `requests` là list cặp `(khách, giây)`. Mỗi khách bị chặn một dòng, theo thứ tự lần bị chặn đầu tiên:

```plaintext
KH01: chặn 3 yêu cầu
Không có khách bị chặn
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Biên khung thời gian.** Với `limit = 1, window = 60`: nhận ở giây 0, từ chối ở giây 59, nhận ở giây 60.

**Bẫy 2 — Yêu cầu bị chặn không chiếm chỗ.** Với `limit = 2, window = 10` và các giây 0, 1, 2, 3, 4, 10, 11, 12: kết quả `True, True, False, False, False, True, True, False`.

**Bẫy 3 — Khách tính riêng, viết khác kiểu.** `kh01 ` là `KH01`; yêu cầu của `KH02` không ảnh hưởng `KH01`.

**Bẫy 4 — Tham số và thời gian sai.** `limit` hoặc `window` nhỏ hơn 1; thời gian giảm.

**Bẫy 5 — 200.000 yêu cầu.** 1.000 khách, mỗi giây 100 yêu cầu, `limit = 5, window = 60`: xong trong 2 giây.

**Kịch bản chạy thử.** Chạy `python chong_spam.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
[True, True, True, True, False, False, True, True, False, True]
KH01: chặn 3 yêu cầu
Từ chối: Thời gian không tăng dần
```

### 4. Yêu cầu

Bạn phụ trách trọn tính năng và phải thực hiện đủ ba phần:

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output: với từng hàm hoặc phương thức, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
- Thiết kế: với mỗi khách cần lưu gì? Vì sao chỉ cần giữ các thời điểm còn nằm trong khung? Vì sao mỗi thời điểm được thêm và bỏ nhiều nhất một lần (chi phí khấu hao)?
- Chạy tay 10 yêu cầu của kịch bản: ghi các thời điểm đang giữ của `KH01`, `KH02` và kết quả sau mỗi yêu cầu.
- Nếu lưu toàn bộ lịch sử của khách trong list và đếm lại mỗi lần, 200.000 yêu cầu tốn khoảng bao nhiêu phép so sánh?
- Bộ dữ liệu thử: lập bảng ít nhất 6 đầu vào phủ đủ 5 bẫy ở mục 3, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật của bài làm.
- Độ phức tạp: ghi Big-O thời gian và bộ nhớ phụ của từng hàm, phương thức theo kích thước dữ liệu, kèm lý do.

**(2) Triển khai code**

- Viết thân các hàm, phương thức còn trống trong `chong_spam.py`. Không đổi tên, tham số, thông báo; hàm, lớp ghi "Có sẵn" giữ nguyên; được thêm thuộc tính và hàm phụ.
- Được dùng `collections.deque`, `dict`, `set`; không dùng `Counter`, `defaultdict` trong `chong_spam.py`.
- Xử lý đủ 5 bẫy ở mục 3; `python chong_spam.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 6 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở những chỗ quyết định độ phức tạp.

**(3) Nghiên cứu mở rộng (viết vào mục cuối của `PHAN_TICH.md`, mức AI-1)**

- Tìm hiểu `collections.Counter` và `collections.defaultdict` (Lesson 04 chỉ nhắc tên): cách tạo, `most_common`, giá trị mặc định khi đọc khóa chưa có.
- Tạo `nghien_cuu.py`: đếm 300.000 lượt bị chặn của 5.000 khách bằng ba cách (dict với `get`, `defaultdict(int)`, `Counter`), kiểm tra ba kết quả bằng nhau, đo thời gian bằng `timeit`, in ba khách bị chặn nhiều nhất.
- Chỉ ra một chỗ dễ sai của `defaultdict`: đọc một khóa chưa có thì điều gì xảy ra với dict? Vì sao điều này nguy hiểm khi dùng cho bảng khách bị chặn? Ghi nguồn đã đọc.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session13_Ex18`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-13-bang-bam/bai-18 rồi chép các tệp vào kho: `chong_spam.py`, `test_chong_spam.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `chong_spam.py`.
4. Mức AI của bài: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
