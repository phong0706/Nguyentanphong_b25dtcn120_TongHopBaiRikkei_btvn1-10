# Bảng giờ khởi hành toàn mạng FUTA từ hàng trăm bến

### 1. Bối cảnh & Vấn đề

![Trung tâm điều hành cần một bảng giờ chung cho khoảng 250 bến, mỗi bến đã có lịch xếp sẵn.](minh_hoa.png)

*Trung tâm điều hành cần một bảng giờ chung cho khoảng 250 bến, mỗi bến đã có lịch xếp sẵn.*

Bạn là kỹ sư phần mềm trong nhóm điều độ của FUTA Bus Lines (xe Phương Trang).

Trung tâm điều hành cần một **bảng giờ khởi hành toàn mạng**: mọi chuyến của mọi bến trong ngày, xếp theo giờ. Mỗi bến gửi lịch của mình là list tuple `(giờ "HH:MM", mã bến)`, **đã xếp theo giờ**. Danh sách các bến `schedules` có thứ tự cố định theo mã vùng; quy định: **cùng giờ thì chuyến của bến đứng trước trong `schedules` đứng trước**. Ví dụ ngày thường ở TP.HCM có ba bến Miền Đông (MĐ), Miền Tây (MT), An Sương (AS); toàn mạng có khoảng **250 bến**, mỗi bến khoảng 200 chuyến một ngày, và kế hoạch năm sau mở rộng lên khoảng 500 bến. Bảng được tính lại mỗi khi một bến đổi lịch, nhiều lần trong giờ cao điểm, nên phải chạy nhanh ngay cả với quy mô sau mở rộng.

Hàm `merge` (có sẵn, Lesson 01) trộn hai lịch. Nhóm cần **hai giải pháp khác nhau** để gộp k lịch, đo, so sánh, rồi chọn một cho bảng toàn mạng. Không dùng `sort()`, `sorted()`.

### 2. Yêu cầu nghiệp vụ

**2.1. `merge_schedules_v1(schedules)` và `merge_schedules_v2(schedules)`**: trả **list mới** gồm mọi chuyến, xếp theo giờ, đúng quy định cùng giờ. Hai hàm cho **cùng kết quả** nhưng **khác nhau về cách làm**, cả hai dựa trên `merge`; không sửa `schedules`.

**2.2. `network_board(schedules)`**: dòng tóm tắt, dùng giải pháp bạn chọn. Kiểm tra theo thứ tự:

```plaintext
Không có bến
Không có chuyến
Bảng toàn mạng: 8 chuyến, sớm nhất 05:30 (MĐ), muộn nhất 23:30 (AS)
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Cùng giờ ở nhiều bến.** 05:30 có ở MĐ và MT: MĐ trước. 22:00 có ở MĐ và AS: MĐ trước. Muộn nhất là chuyến đứng cuối bảng.

**Bẫy 2 — Không bến, bến rỗng.** `[]` in `Không có bến`; mọi bến đều rỗng in `Không có chuyến`.

**Bẫy 3 — Một bến.** Kết quả bằng lịch của bến đó nhưng là **list mới**: trung tâm thêm chuyến tăng cường vào bảng không được làm đổi lịch của bến.

**Bẫy 4 — Số bến lẻ.** 3, 5, 7 bến: không bỏ sót bến nào, không đổi quy định cùng giờ.

**Bẫy 5 — Toàn mạng.** 512 bến × 200 chuyến (dự kiến mở rộng mạng), `network_board` xong trong **2 giây**. Một trong hai giải pháp tự nhiên sẽ không đạt; đo để biết là giải pháp nào.

**Kịch bản chạy thử.** Chạy `python bang_toan_mang.py` phải in ra đúng (dòng đầu so kết quả hai giải pháp, rồi in bảng):

```plaintext
True | 05:30 MĐ, 05:30 MT, 07:00 AS, 09:15 MĐ, 13:00 MT, 22:00 MĐ, 22:00 AS, 23:30 AS
Bảng toàn mạng: 8 chuyến, sớm nhất 05:30 (MĐ), muộn nhất 23:30 (AS)
Không có bến | Không có chuyến
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ ba phần sau:

**(1) Đề xuất và phân tích nhiều giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của ba hàm: kiểu dữ liệu đầu vào, giá trị trả về trong trường hợp thường và trong từng bẫy.
- Đề xuất **ít nhất hai giải pháp** khác nhau, chỉ dùng kiến thức đã học. Với mỗi giải pháp: mô tả ý tưởng trong 2–3 câu, minh họa trên ba bến của kịch bản, viết giải thuật từng bước (B1, B2, …).
- Tính số phần tử được chép qua các lần `merge` của mỗi giải pháp với k bến, mỗi bến m chuyến (công thức theo k và m), rồi kiểm chứng bằng một biến đếm với k = 16, 64, 256, 512 và m = 200. Đo thêm thời gian bằng `timeit`; ghi phiên bản Python và máy đo.
- Chứng minh (bằng lời, trên ví dụ) rằng mỗi giải pháp giữ đúng quy định cùng giờ. Nếu trộn các cặp không kề nhau (bến 1 với bến 3) thì quy định còn đúng không?
- So sánh các giải pháp theo bảng 5 tiêu chí: thời gian (Big-O), bộ nhớ phụ (Big-O), kết quả đo, độ dễ đọc và dễ bảo trì, mức phù hợp với bối cảnh (ba bến của một thành phố, 512 bến khi mở rộng mạng).
- Chọn giải pháp cho `network_board` và nêu lý do. So thêm với cách nối mọi lịch rồi chạy Merge sort.

**(2) Chạy tay**

- Với mỗi giải pháp, chạy tay ba bến của kịch bản: ghi các lần gọi `merge`, hai list đem trộn và kết quả.

**(3) Triển khai code**

- Viết thân các hàm trong `bang_toan_mang.py`. Không đổi tên hàm, tham số, thông báo; giữ nguyên `merge`; được thêm hàm phụ.
- Hai hàm `_v1`, `_v2` cho cùng kết quả nhưng khác nhau về cách làm; `network_board` dùng giải pháp đã chọn.
- Không dùng `sort()`, `sorted()`.
- Xử lý đủ 5 bẫy; `python bang_toan_mang.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 8 test có sẵn (các test về giải pháp chạy trên cả hai hàm `_v1`, `_v2`).
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích nêu ý tưởng và độ phức tạp ở đầu mỗi hàm.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session17_Ex14`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-17-merge-sort-va-sap-xep-trong-python/bai-14 rồi chép các tệp vào kho: `bang_toan_mang.py`, `test_bang_toan_mang.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `bang_toan_mang.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
