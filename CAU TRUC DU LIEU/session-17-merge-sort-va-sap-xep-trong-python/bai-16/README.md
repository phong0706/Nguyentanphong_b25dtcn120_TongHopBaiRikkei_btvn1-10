# Giá trung vị của tuyến từ hai kênh bán vé FUTA

### 1. Bối cảnh & Vấn đề

![Phòng định giá cần giá trung vị của vé bán qua ứng dụng và đại lý, tính lại hàng nghìn lần mỗi giờ.](minh_hoa.png)

*Phòng định giá cần giá trung vị của vé bán qua ứng dụng và đại lý, tính lại hàng nghìn lần mỗi giờ.*

Bạn là kỹ sư phần mềm trong nhóm định giá của FUTA Bus Lines (xe Phương Trang).

Vé của một tuyến được bán qua hai kênh: **ứng dụng** và **đại lý**. Mỗi kênh trả về list giá (nghìn đồng) của các vé đã bán trong ngày, **đã xếp tăng dần**. Phòng định giá cần **giá trung vị** của mọi vé hai kênh cộng lại: giá đứng giữa khi xếp tất cả các vé theo giá. Tổng số vé lẻ thì trung vị là giá ở giữa; tổng số vé chẵn thì trung vị là trung bình cộng của hai giá ở giữa. Trung vị được chọn thay cho trung bình vì không bị vài vé giá đặc biệt (vé Tết, vé khuyến mãi) kéo lệch.

Ví dụ: ứng dụng bán 250, 260, 290, 310; đại lý bán 240, 275, 280. Xếp chung: 240, 250, 260, **275**, 280, 290, 310; trung vị là 275. Đại lý bán thêm vé 300 thì có 8 vé, hai giá giữa là 275 và 280, trung vị là 277.5.

Bảng điều khiển của phòng định giá tính lại trung vị mỗi khi có vé mới, hàng nghìn lần mỗi giờ. Nhóm cần **hai giải pháp khác nhau**, đếm, đo, so sánh, rồi chọn một giải pháp. Không dùng `sort()`, `sorted()`, `min()`, `max()`, và không nối hai list rồi xếp lại.

### 2. Yêu cầu nghiệp vụ

**2.1. `median_v1(a, b)` và `median_v2(a, b)`**: trả giá trung vị của mọi giá trong hai list đã xếp (tổng số giá ít nhất 1). Hai hàm cho **cùng kết quả** nhưng **khác nhau về cách làm**; cả hai **không sửa** `a`, `b`.

**2.2. `median_line(a, b)`**: dòng hiển thị, dùng giải pháp bạn chọn. Giá nguyên in không có phần thập phân, giá lẻ in một chữ số thập phân:

```plaintext
Không có dữ liệu giá
Giá trung vị: 275 nghìn
Giá trung vị: 277.5 nghìn
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Tổng số vé chẵn.** Lấy trung bình hai giá giữa; hai giá giữa có thể nằm ở hai kênh khác nhau.

**Bẫy 2 — Một kênh rỗng, một kênh hết sớm.** `([], [270])` cho 270; `([1, 2, 3], [100, 200, 300, 400])`: kênh đầu hết trước khi tới giữa, trung vị là 100.

**Bẫy 3 — Không có vé.** Hai kênh đều rỗng: `Không có dữ liệu giá`, không báo lỗi Python.

**Bẫy 4 — Không sửa dữ liệu.** Hai list giá giữ nguyên sau mọi lời gọi.

**Bẫy 5 — Gọi liên tục.** Hai kênh mỗi kênh 3.000 vé, `median_line` gọi 1.000 lần liên tiếp phải xong trong **3 giây**.

**Kịch bản chạy thử.** Chạy `python gia_trung_vi.py` phải in ra đúng (dòng đầu in thêm kết quả của hai giải pháp để đối chiếu):

```plaintext
275 275 | Giá trung vị: 275 nghìn
Giá trung vị: 277.5 nghìn
Giá trung vị: 270 nghìn | Không có dữ liệu giá
Dữ liệu gốc: [250, 260, 290, 310] [240, 275, 280]
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ ba phần sau:

**(1) Đề xuất và phân tích nhiều giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của ba hàm: kiểu dữ liệu đầu vào, giá trị trả về trong trường hợp thường và trong từng bẫy.
- Đề xuất **ít nhất hai giải pháp** khác nhau, chỉ dùng kiến thức đã học. Với mỗi giải pháp: mô tả ý tưởng trong 2–3 câu, minh họa trên ví dụ ở mục 1, viết giải thuật từng bước (B1, B2, …). Gợi ý: có cần biết vị trí của mọi vé, hay chỉ cần đi tới giữa?
- Đếm số phép so sánh và số ô nhớ phụ của hai giải pháp bằng công thức theo n, m, rồi kiểm chứng bằng biến đếm với n = m = 1.000, 2.000, 4.000. Đo thêm thời gian bằng `timeit`; ghi phiên bản Python và máy đo.
- So sánh các giải pháp theo bảng 5 tiêu chí: thời gian (Big-O và hằng số), bộ nhớ phụ (Big-O), kết quả đo, độ dễ đọc và dễ bảo trì, mức phù hợp với bối cảnh (gọi hàng nghìn lần mỗi giờ).
- Chọn giải pháp cho `median_line` và nêu lý do. Khi nào giải pháp còn lại hợp hơn (gợi ý: khi cần cả list đã gộp cho báo cáo khác)?

**(2) Chạy tay**

- Với mỗi giải pháp, chạy tay ví dụ 4 + 4 vé ở mục 1: ghi `i`, `j`, giá được lấy ở từng bước, tới khi có kết quả.

**(3) Triển khai code**

- Viết thân các hàm trong `gia_trung_vi.py`. Không đổi tên hàm, tham số, thông báo; được thêm hàm phụ.
- Hai hàm `_v1`, `_v2` cho cùng kết quả nhưng khác nhau về cách làm; `median_line` dùng giải pháp đã chọn.
- Không dùng `sort()`, `sorted()`, `min()`, `max()`; không nối hai list rồi xếp lại.
- Xử lý đủ 5 bẫy; `python gia_trung_vi.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 8 test có sẵn (các test về giải pháp chạy trên cả hai hàm `_v1`, `_v2`).
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích nêu ý tưởng và độ phức tạp ở đầu mỗi hàm.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session17_Ex16`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-17-merge-sort-va-sap-xep-trong-python/bai-16 rồi chép các tệp vào kho: `gia_trung_vi.py`, `test_gia_trung_vi.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `gia_trung_vi.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
