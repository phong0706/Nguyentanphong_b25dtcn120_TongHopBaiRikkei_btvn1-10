# Bảng thi đua và danh bạ tài xế FUTA

### 1. Bối cảnh & Vấn đề

![Phòng vận hành cần bảng thi đua nhiều tiêu chí và danh bạ tên giảm dần; dữ liệu nhập tay có bản ghi lỗi.](minh_hoa.png)

*Phòng vận hành cần bảng thi đua nhiều tiêu chí và danh bạ tên giảm dần; dữ liệu nhập tay có bản ghi lỗi.*

Bạn là kỹ sư phần mềm trong nhóm nhân sự vận hành của FUTA Bus Lines (xe Phương Trang).

Cuối mỗi tháng, phòng vận hành công bố **bảng thi đua tài xế** để trao thưởng, và in **danh bạ tài xế** dán ở phòng điều độ. Mỗi tài xế là tuple `(mã, tên gọi, số chuyến trong tháng, điểm hài lòng của khách)`; tên trong bài là tên giả định. Dữ liệu được nhập tay từ các bến nên có bản ghi lỗi (điểm ngoài 0–5, số chuyến âm), phải loại ra và báo lại cho bến. Năm ngoái, bảng thi đua in nhầm thứ tự hai tài xế bằng điểm vì nhóm dùng `reverse=True` cho cả khóa, và một tài xế đã khiếu nại vì mất suất thưởng của tháng.

Hai quy tắc xếp:

- **`thi đua`**: điểm hài lòng **giảm dần**; cùng điểm thì số chuyến **giảm dần**; cùng nữa thì mã **tăng dần**.
- **`danh bạ`**: tên gọi **giảm dần** (Z về A, theo thứ tự so sánh chuỗi của Python); cùng tên thì mã **tăng dần**.

Nhóm dùng `sorted` của Python (Lesson 04) thay vì tự viết thuật toán, nhưng phải chọn khóa đúng: một quy tắc làm được bằng **một lượt** khóa tuple, quy tắc còn lại thì không đổi dấu được chuỗi, phải dựa vào **tính ổn định** và xếp **hai lượt**.

### 2. Yêu cầu nghiệp vụ

**2.1. `valid_drivers(drivers)`**: trả `(list hợp lệ, list thông báo)`; kiểm tra điểm trước, số chuyến sau; giữ thứ tự ban đầu ở cả hai list:

```plaintext
Bỏ qua TX999: điểm 5.5
Bỏ qua TX888: số chuyến -2
```

**2.2. `rank_drivers(drivers, rule)`**: quy tắc qua `normalize` (có sẵn); trả list mã theo quy tắc, hoặc `Quy tắc không hợp lệ: doanh thu`.

**2.3. `board(drivers, rule, k)`**: bỏ bản ghi lỗi, xếp theo quy tắc, lấy k dòng đầu dạng `1. TX098 Hưng 4.9 điểm, 61 chuyến`, rồi nối các dòng `Bỏ qua ...`. Quy tắc sai trả list một dòng thông báo. `k <= 0` thì không có dòng xếp hạng; k lớn hơn số tài xế thì lấy hết.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Ba tầng bằng nhau.** TX098 và TX117 cùng 4.9 điểm, cùng 61 chuyến: mã nhỏ trước. TX150 và TX204 cùng 4.8 điểm, 52 chuyến: TX150 trước dù TX204 đứng trước trong dữ liệu.

**Bẫy 2 — Chiều giảm của chuỗi.** Danh bạ tên giảm dần nhưng mã **tăng dần** trong cùng tên: hai tài xế tên Minh phải là TX150 rồi TX204. Dùng `reverse=True` cho cả khóa `(tên, mã)` sẽ đảo luôn mã.

**Bẫy 3 — Bản ghi lỗi.** Điểm 5.5, số chuyến âm: không vào bảng, xuất hiện ở các dòng `Bỏ qua` cuối bảng, theo thứ tự ban đầu.

**Bẫy 4 — Quy tắc và k ở biên.** Quy tắc viết hoa, thừa khoảng trắng vẫn nhận; quy tắc sai trả thông báo; `k = 0` và k = 99 đúng như mục 2.3.

**Bẫy 5 — Không sửa dữ liệu, chạy nhanh.** List tài xế không đổi sau mọi lời gọi; 5.000 tài xế, `rank_drivers` theo danh bạ xong trong 1 giây.

**Kịch bản chạy thử.** Chạy `python thi_dua_tai_xe.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
1. TX098 Hưng 4.9 điểm, 61 chuyến
2. TX117 Khang 4.9 điểm, 61 chuyến
3. TX150 Minh 4.8 điểm, 52 chuyến
4. TX204 Minh 4.8 điểm, 52 chuyến
Bỏ qua TX999: điểm 5.5
Danh bạ: ['TX221', 'TX150', 'TX204', 'TX309', 'TX117', 'TX098']
['Quy tắc không hợp lệ: doanh thu']
1 7
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output: với từng hàm, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
- Thiết kế khóa cho quy tắc `thi đua` (một lượt) và giải thích vì sao đổi dấu được ở đây.
- Thiết kế `danh bạ` bằng hai lượt: lượt nào trước, lượt nào sau, vì sao; chạy tay hai lượt trên sáu tài xế hợp lệ của kịch bản. Chỉ ra kết quả sai nếu dùng `reverse=True` với khóa `(tên, mã)`.
- Giải thuật `board` từng bước (B1, B2, …) và lưu đồ.
- Bộ dữ liệu thử: lập bảng ít nhất 6 đầu vào phủ đủ 5 bẫy ở mục 3, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật.
- Độ phức tạp thời gian và bộ nhớ phụ của `rank_drivers` hai quy tắc và của `board` theo n tài xế.

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `thi_dua_tai_xe.py`. Không đổi tên, tham số, thông báo; hàm ghi "Có sẵn" và `RULES` giữ nguyên.
- Dùng `sorted` với `key`, `reverse` và tính ổn định; không tự viết thuật toán sắp xếp; không dùng `list.sort()` trên list của người gọi.
- Xử lý đủ 5 bẫy ở mục 3; `python thi_dua_tai_xe.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 6 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích giải thích từng khóa.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session17_Ex10`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-17-merge-sort-va-sap-xep-trong-python/bai-10 rồi chép các tệp vào kho: `thi_dua_tai_xe.py`, `test_thi_dua_tai_xe.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `thi_dua_tai_xe.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
