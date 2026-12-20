# Điểm đánh giá trung bình và cảnh báo tài xế của Xanh SM

### 1. Bối cảnh & Vấn đề

![Bộ phận chất lượng tính điểm trung bình của hàng chục nghìn tài xế từ hàng trăm nghìn đánh giá mỗi tuần.](minh_hoa.png)

*Bộ phận chất lượng tính điểm trung bình của hàng chục nghìn tài xế từ hàng trăm nghìn đánh giá mỗi tuần.*

Sau mỗi chuyến, khách chấm tài xế từ 1 đến 5 sao. Bộ phận chất lượng của Xanh SM tính **điểm trung bình** của từng tài xế trong tuần và gửi lời nhắc nhở cho tài xế có điểm thấp. Danh sách đánh giá là list cặp `(mã tài xế, số sao)` theo thời gian; danh sách tài xế cần xét là list mã do trưởng nhóm chọn (một đội xe, một ca).

Dữ liệu đánh giá có lỗi do ứng dụng bản cũ: mã tài xế có chữ thường hoặc khoảng trắng (chuẩn hóa bằng `normalize`, có sẵn), và số sao có thể sai (0, 6, 4.5, hoặc chuỗi `"5"`). Đánh giá có số sao không hợp lệ theo `is_valid_stars` (có sẵn) bị **bỏ qua**, không tính vào trung bình và không tính vào số đánh giá.

Một tuần có khoảng 200.000 đánh giá; một lần xét có thể gồm 20.000 tài xế.

Lời nhắc nhở ảnh hưởng tới thu nhập của tài xế (tài xế bị nhắc ba tuần liền sẽ bị tạm ngừng nhận chuyến giờ cao điểm), nên bộ phận chất lượng yêu cầu cách tính phải đúng và giải thích được: chỉ tính đánh giá hợp lệ, không nhắc tài xế có quá ít đánh giá.

### 2. Yêu cầu nghiệp vụ

**2.1. `averages_v1(ratings, drivers)` và `averages_v2(ratings, drivers)`**: mỗi hàm cài một giải pháp, trả dict `mã tài xế (đã chuẩn hóa) -> (trung bình, số đánh giá hợp lệ)`, theo thứ tự của `drivers`. Trung bình làm tròn 2 chữ số bằng `round(x, 2)`; tài xế chưa có đánh giá hợp lệ là `(None, 0)`. Tài xế có đánh giá nhưng không nằm trong `drivers` không xuất hiện. Hai hàm cho cùng kết quả nhưng **khác nhau về cách làm**.

**2.2. `warning_lines(ratings, drivers, threshold)`**: dùng giải pháp bạn chọn; mỗi tài xế có **ít nhất 3** đánh giá hợp lệ và trung bình **nhỏ hơn** `threshold` là một dòng, theo thứ tự của `drivers`:

```plaintext
TX1002: 3.33 sao (3 đánh giá) - cần nhắc nhở
Không có tài xế cần nhắc nhở
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Số sao sai.** 0, 6, 4.5, `"5"` bị bỏ qua.

**Bẫy 2 — Chưa có đánh giá.** Tài xế không có đánh giá hợp lệ là `(None, 0)`, không được báo lỗi chia cho 0, không bị cảnh báo.

**Bẫy 3 — Ít đánh giá.** Tài xế chỉ có 1–2 đánh giá thấp chưa bị cảnh báo.

**Bẫy 4 — Viết khác kiểu, tài xế ngoài danh sách.** `tx1001 ` là `TX1001`; đánh giá của tài xế không được xét không ảnh hưởng gì.

**Bẫy 5 — Tuần lớn.** 200.000 đánh giá, 20.000 tài xế: `warning_lines` xong trong 2 giây. Giải pháp chậm vẫn phải đúng với dữ liệu nhỏ, vì test so sánh hai giải pháp trên 200 bộ dữ liệu ngẫu nhiên.

**Kịch bản chạy thử.** Chạy `python diem_danh_gia.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
{'TX1001': (4.67, 3), 'TX1002': (3.33, 3), 'TX1003': (3.67, 3), 'TX1004': (None, 0)}
TX1002: 3.33 sao (3 đánh giá) - cần nhắc nhở
TX1003: 3.67 sao (3 đánh giá) - cần nhắc nhở
True
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ ba phần sau:

**(1) Đề xuất và phân tích nhiều giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của các hàm: kiểu dữ liệu đầu vào, giá trị trả về trong trường hợp thường và trong từng bẫy.
- Đề xuất **ít nhất hai giải pháp** khác nhau về cách làm cho việc tính trung bình của từng tài xế. Với mỗi giải pháp: mô tả ý tưởng trong 2–3 câu, minh họa trên ví dụ ở mục 1, viết mã giả.
- Đo thời gian hai giải pháp bằng `timeit` với n = 10.000, 20.000, 40.000 đánh giá và k = n / 10 tài xế. Ghi bảng số đo, phiên bản Python và máy đo. Đếm thêm số phép so sánh bằng một biến đếm.
- So sánh các giải pháp theo bảng 5 tiêu chí: thời gian (Big-O), bộ nhớ phụ (Big-O), kết quả đo, độ dễ đọc và dễ bảo trì, mức phù hợp với bối cảnh của bài.
- Chọn giải pháp dùng cho hàm hiển thị và nêu lý do dựa trên bảng so sánh. Lựa chọn không có lý do không được tính điểm.

**(2) Chạy tay**

- Với mỗi giải pháp, chạy tay 12 đánh giá của kịch bản: ghi tổng và số đánh giá của từng tài xế sau mỗi bước (giải pháp 1: sau mỗi tài xế; giải pháp 2: sau mỗi đánh giá), và số lần duyệt qua danh sách đánh giá.

**(3) Triển khai code**

- Viết thân các hàm trong `diem_danh_gia.py`. Không đổi tên hàm, tham số, thông báo; hàm ghi "Có sẵn" giữ nguyên.
- Hai hàm `_v1`, `_v2` cho cùng kết quả trên mọi đầu vào nhưng khác nhau về cách làm.
- Không dùng `collections`, không dùng thư viện thống kê.
- Xử lý đủ 5 bẫy ở mục 3; `python diem_danh_gia.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 6 test có sẵn (các test về giải pháp chạy trên cả hai hàm `_v1`, `_v2`).
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích nêu ý tưởng và độ phức tạp ở đầu mỗi hàm.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session13_Ex16`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-13-bang-bam/bai-16 rồi chép các tệp vào kho: `diem_danh_gia.py`, `test_diem_danh_gia.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `diem_danh_gia.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
