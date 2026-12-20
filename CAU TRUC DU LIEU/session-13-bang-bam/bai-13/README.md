# Phát hiện yêu cầu đặt xe bị gửi lặp trên Xanh SM

### 1. Bối cảnh & Vấn đề

![Khách bấm "Đặt xe" nhiều lần khi mạng chậm; mỗi yêu cầu lặp gọi thêm một tài xế tới đón cùng một người.](minh_hoa.png)

*Khách bấm "Đặt xe" nhiều lần khi mạng chậm; mỗi yêu cầu lặp gọi thêm một tài xế tới đón cùng một người.*

Ứng dụng Xanh SM gửi **yêu cầu đặt xe** lên máy chủ mỗi khi khách bấm "Đặt xe". Khi mạng chậm, khách thường bấm nhiều lần, và ứng dụng bản cũ gửi lại yêu cầu khi không nhận được phản hồi. Mỗi yêu cầu lặp làm hệ thống gọi thêm một tài xế tới đón cùng một khách: tài xế chạy không, khách bị trừ phí hủy chuyến.

Mỗi yêu cầu được ghi thành chuỗi `"mã khách>điểm đến"`, ví dụ `"KH002>HOANKIEM"`. Hai yêu cầu là **lặp** nếu giống nhau sau khi chuẩn hóa bằng `normalize` (có sẵn: bỏ khoảng trắng hai đầu, chữ in hoa). Nhóm hỗ trợ cần biết yêu cầu lặp **xảy ra sớm nhất**: duyệt danh sách theo thời gian, yêu cầu đầu tiên trùng với một yêu cầu đứng trước nó.

Ví dụ: với `["KH001>NOIBAI", "KH002>HOANKIEM", "KH003>MYDINH", "kh002>hoankiem ", "KH001>NOIBAI"]`, yêu cầu thứ 4 lặp lại yêu cầu thứ 2 (vị trí đếm từ 1). Yêu cầu thứ 5 cũng lặp (lại yêu cầu thứ 1) nhưng xảy ra muộn hơn. Mã khách trong bài là mã giả định.

Trong giờ cao điểm, một máy chủ nhận khoảng 200.000 yêu cầu mỗi phút, và nhóm hỗ trợ muốn chạy kiểm tra này sau mỗi phút.

Kết quả kiểm tra được dùng để hủy tự động yêu cầu lặp trước khi hệ thống gọi tài xế, nên câu trả lời phải đúng tuyệt đối: báo nhầm một yêu cầu thật là lặp thì khách không có xe, còn bỏ sót thì hai tài xế tới đón cùng một người.

### 2. Yêu cầu nghiệp vụ

**2.1. `first_repeat_v1(requests)` và `first_repeat_v2(requests)`**: mỗi hàm cài một giải pháp, trả tuple `(vị trí lần đầu, vị trí lặp)` của yêu cầu lặp sớm nhất (theo vị trí lặp), hoặc `None` nếu không có. Hai hàm cho cùng kết quả nhưng **khác nhau về cách làm**; không sửa list đầu vào.

**2.2. `repeat_message(requests)`**: dùng giải pháp bạn chọn:

```plaintext
Yêu cầu thứ 4 (KH002>HOANKIEM) lặp lại yêu cầu thứ 2.
Không có yêu cầu lặp trong 3 yêu cầu.
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Không lặp.** Mọi yêu cầu khác nhau, kể cả cùng khách khác điểm đến: trả `None`.

**Bẫy 2 — Rỗng, một yêu cầu.** `[]` và `["A"]` đều trả `None`; thông báo ghi đúng số yêu cầu.

**Bẫy 3 — "Sớm nhất" theo vị trí lặp.** `["A", "B", "B", "A"]` cho `(2, 3)`, không phải `(1, 4)`.

**Bẫy 4 — Viết khác kiểu.** `kh002>hoankiem ` và `KH002>HOANKIEM` là cùng một yêu cầu; thông báo in dạng đã chuẩn hóa.

**Bẫy 5 — 200.000 yêu cầu.** `repeat_message` trả lời trong 1 giây khi yêu cầu lặp nằm ở cuối danh sách. Giải pháp chậm vẫn phải đúng với dữ liệu nhỏ, vì test so sánh hai giải pháp trên 200 danh sách ngẫu nhiên.

**Kịch bản chạy thử.** Chạy `python yeu_cau_lap.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
(2, 4) (2, 4)
Yêu cầu thứ 4 (KH002>HOANKIEM) lặp lại yêu cầu thứ 2.
Không có yêu cầu lặp trong 3 yêu cầu.
Không có yêu cầu lặp trong 0 yêu cầu.
Yêu cầu thứ 200001 (KH000123>Q1) lặp lại yêu cầu thứ 124.
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ ba phần sau:

**(1) Đề xuất và phân tích nhiều giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của các hàm: kiểu dữ liệu đầu vào, giá trị trả về trong trường hợp thường và trong từng bẫy.
- Đề xuất **ít nhất hai giải pháp** khác nhau về cách làm cho việc tìm yêu cầu lặp sớm nhất. Với mỗi giải pháp: mô tả ý tưởng trong 2–3 câu, minh họa trên ví dụ ở mục 1, viết mã giả.
- Đo thời gian hai giải pháp bằng `timeit` với n = 2.000, 4.000, 8.000 yêu cầu không lặp (trường hợp xấu nhất). Ghi bảng số đo, phiên bản Python và máy đo. Đếm thêm số phép so sánh bằng một biến đếm.
- So sánh các giải pháp theo bảng 5 tiêu chí: thời gian (Big-O), bộ nhớ phụ (Big-O), kết quả đo, độ dễ đọc và dễ bảo trì, mức phù hợp với bối cảnh của bài.
- Chọn giải pháp dùng cho hàm hiển thị và nêu lý do dựa trên bảng so sánh. Lựa chọn không có lý do không được tính điểm.

**(2) Chạy tay**

- Với mỗi giải pháp, chạy tay danh sách ví dụ ở mục 1: ghi dữ liệu trung gian sau mỗi yêu cầu (với giải pháp dùng cấu trúc phụ, ghi cấu trúc đó) và số phép so sánh tới khi tìm thấy.

**(3) Triển khai code**

- Viết thân các hàm trong `yeu_cau_lap.py`. Không đổi tên hàm, tham số, thông báo; hàm ghi "Có sẵn" giữ nguyên.
- Hai hàm `_v1`, `_v2` cho cùng kết quả trên mọi đầu vào nhưng khác nhau về cách làm.
- Không dùng `collections`, không sắp xếp danh sách.
- Xử lý đủ 5 bẫy ở mục 3; `python yeu_cau_lap.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 6 test có sẵn (các test về giải pháp chạy trên cả hai hàm `_v1`, `_v2`).
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích nêu ý tưởng và độ phức tạp ở đầu mỗi hàm.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session13_Ex13`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-13-bang-bam/bai-13 rồi chép các tệp vào kho: `yeu_cau_lap.py`, `test_yeu_cau_lap.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `yeu_cau_lap.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
