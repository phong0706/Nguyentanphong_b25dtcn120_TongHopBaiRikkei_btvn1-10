# Ghép chuyến đi chung cùng tuyến cho Xanh SM

### 1. Bối cảnh & Vấn đề

![Hai khách cùng điểm đón, cùng điểm đến được ghép chung một xe; hệ thống phải tìm người chờ trên tuyến ngay khi có yêu cầu mới.](minh_hoa.png)

*Hai khách cùng điểm đón, cùng điểm đến được ghép chung một xe; hệ thống phải tìm người chờ trên tuyến ngay khi có yêu cầu mới.*

Dịch vụ **đi chung** của Xanh SM cho hai khách cùng điểm đón và cùng điểm đến đi chung một xe, mỗi người trả khoảng 60% giá. Yêu cầu đi chung đến theo thứ tự đặt; mỗi yêu cầu là bộ `(mã khách, điểm đón, điểm đến)`. Quy tắc ghép:

- Khi một yêu cầu đến, nếu đang có **một khách chờ trên cùng tuyến** (cùng điểm đón **và** cùng điểm đến, đúng chiều) thì ghép hai người thành một cặp, khách chờ đứng trước trong cặp; tuyến đó không còn ai chờ.
- Nếu không có ai chờ trên tuyến đó thì khách mới vào hàng chờ của tuyến.
- Khách gửi lại yêu cầu trên tuyến mình đang chờ thì bỏ qua yêu cầu mới (không tự ghép với chính mình).

Tên điểm do khách gõ nên phải chuẩn hóa bằng `route_of` (có sẵn: bỏ khoảng trắng hai đầu, chữ in hoa, trả tuple `(điểm đón, điểm đến)`). Mã khách trong bài là mã giả định.

Ví dụ: `KH01` chờ ở tuyến Mỹ Đình → Nội Bài; `KH03` đặt `mỹ đình ` → `nội bài` nên được ghép với `KH01`. `KH04` đi chiều ngược lại (Nội Bài → Mỹ Đình) nên không ghép với ai.

Giờ cao điểm sân bay có khoảng 100.000 yêu cầu đi chung trên hàng chục nghìn tuyến khác nhau.

Khách đi chung đã chấp nhận chờ thêm vài phút để được giá rẻ, nhưng nếu hệ thống ghép chậm hoặc ghép sai chiều, khách sẽ hủy và đặt xe riêng. Vì vậy việc tìm người chờ trên cùng tuyến phải gần như tức thì, kể cả khi hàng chờ có hàng chục nghìn người.

### 2. Yêu cầu nghiệp vụ

**2.1. `match_v1(requests)` và `match_v2(requests)`**: mỗi hàm cài một giải pháp, trả tuple `(pairs, waiting)`: `pairs` là list cặp `(khách chờ, khách mới)` theo thứ tự ghép; `waiting` là list khách còn chờ theo thứ tự đặt. Hai hàm cho cùng kết quả nhưng **khác nhau về cách làm**.

**2.2. `match_lines(requests)`**: dùng giải pháp bạn chọn, trả các dòng:

```plaintext
Ghép KH01 + KH03
Còn chờ: KH04, KH06, KH07
Còn chờ: không có
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Chiều ngược lại.** X → Y và Y → X là hai tuyến khác nhau.

**Bẫy 2 — Viết khác kiểu.** `mỹ đình ` và `Mỹ Đình` là một điểm.

**Bẫy 3 — Tự ghép.** Một khách gửi hai yêu cầu cùng tuyến không được ghép với chính mình; yêu cầu thứ hai bị bỏ qua.

**Bẫy 4 — Danh sách rỗng, không ai còn chờ.** Dòng cuối ghi `Còn chờ: không có`.

**Bẫy 5 — 100.000 yêu cầu.** 50.000 tuyến, mỗi tuyến hai khách: ghép xong trong 1 giây. Giải pháp chậm vẫn phải đúng với dữ liệu nhỏ, vì test so sánh hai giải pháp trên 200 danh sách ngẫu nhiên.

**Kịch bản chạy thử.** Chạy `python ghep_chuyen.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
Ghép KH01 + KH03
Ghép KH02 + KH05
Còn chờ: KH04, KH06, KH07
True
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ ba phần sau:

**(1) Đề xuất và phân tích nhiều giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của các hàm: kiểu dữ liệu đầu vào, giá trị trả về trong trường hợp thường và trong từng bẫy.
- Đề xuất **ít nhất hai giải pháp** khác nhau về cách làm cho việc tìm khách đang chờ trên cùng tuyến. Với mỗi giải pháp: mô tả ý tưởng trong 2–3 câu, minh họa trên ví dụ ở mục 1, viết mã giả.
- Đo thời gian hai giải pháp bằng `timeit` với n = 2.000, 4.000, 8.000 yêu cầu trên n tuyến khác nhau (không ai được ghép: trường hợp xấu nhất của việc duyệt hàng chờ). Ghi bảng số đo, phiên bản Python và máy đo. Đếm thêm số phép so sánh bằng một biến đếm.
- So sánh các giải pháp theo bảng 5 tiêu chí: thời gian (Big-O), bộ nhớ phụ (Big-O), kết quả đo, độ dễ đọc và dễ bảo trì, mức phù hợp với bối cảnh của bài.
- Chọn giải pháp dùng cho hàm hiển thị và nêu lý do dựa trên bảng so sánh. Lựa chọn không có lý do không được tính điểm.

**(2) Chạy tay**

- Với mỗi giải pháp, chạy tay tám yêu cầu của kịch bản: ghi cấu trúc chờ và các cặp đã ghép sau mỗi yêu cầu, và số phép so sánh tuyến.

**(3) Triển khai code**

- Viết thân các hàm trong `ghep_chuyen.py`. Không đổi tên hàm, tham số, thông báo; hàm ghi "Có sẵn" giữ nguyên.
- Hai hàm `_v1`, `_v2` cho cùng kết quả trên mọi đầu vào nhưng khác nhau về cách làm.
- Không dùng `collections`; không sửa list đầu vào.
- Xử lý đủ 5 bẫy ở mục 3; `python ghep_chuyen.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 6 test có sẵn (các test về giải pháp chạy trên cả hai hàm `_v1`, `_v2`).
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích nêu ý tưởng và độ phức tạp ở đầu mỗi hàm.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session13_Ex14`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-13-bang-bam/bai-14 rồi chép các tệp vào kho: `ghep_chuyen.py`, `test_ghep_chuyen.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `ghep_chuyen.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
