# Tra xe theo biển số đọc nhầm ở cổng bãi xe Xanh SM

### 1. Bối cảnh & Vấn đề

![Camera cổng bãi đọc nhầm một ký tự khi trời mưa; hệ thống phải gợi ý biển đúng trong vài mili giây để không gây ùn xe.](minh_hoa.png)

*Camera cổng bãi đọc nhầm một ký tự khi trời mưa; hệ thống phải gợi ý biển đúng trong vài mili giây để không gây ùn xe.*

Camera ở cổng các bãi xe Xanh SM đọc **biển số** xe ra vào rồi tra mã xe để mở cổng tự động. Camera đọc được nhiều kiểu viết (`30A-123.45`, `30a12345`, `30A 123 45`), và trời mưa hoặc biển bẩn thì hay **đọc nhầm một ký tự** giữa các cặp dễ lẫn: `0` và `D`, `8` và `B`, `1` và `I`, `5` và `S`, `2` và `Z` (bảng `LOOK_ALIKE` có sẵn). Khi đọc nhầm, nhân viên bảo vệ phải kiểm tra bằng mắt; hệ thống nên gợi ý biển số **có thể là** để nhân viên xác nhận nhanh.

Mỗi bãi lớn có hàng chục nghìn xe đăng ký; cổng phải phản hồi trong vài mili giây để không gây ùn xe giờ cao điểm. Mã xe trong bài là mã giả định.

`normalize_plate` (có sẵn) bỏ dấu gạch, dấu chấm, khoảng trắng và đổi in hoa. Biển hợp lệ sau chuẩn hóa: **2 chữ số, 1 chữ cái (A–Z), rồi 4 hoặc 5 chữ số**, ví dụ `30A12345`, `30A1234`.

### 2. Yêu cầu nghiệp vụ

**2.1. `is_valid_plate(plate)`**: `True` nếu biển đã chuẩn hóa đúng dạng.

**2.2. `add(raw, vehicle)`**:

```plaintext
Đã ghi 30A12345 -> XE1001
Biển số đã có: 30A12345 (XE1001)
Biển số không hợp lệ: 3OA-111.11
```

**2.3. `find(raw)`**: mã xe hoặc `None`.

**2.4. `find_similar(raw)`**: list biển **đã ghi** khác biển đọc được (đã chuẩn hóa) **đúng một ký tự**, và hai ký tự khác nhau đó là một cặp trong `LOOK_ALIKE`; theo thứ tự vị trí ký tự khác nhau, từ trái sang phải. Biển đọc được có thể sai dạng (ví dụ `30AI2345`), vì chính ký tự đọc nhầm làm nó sai dạng.

**2.5. `gate_message(raw)`**: có xe thì mở cổng; không có thì gợi ý (nhiều gợi ý thì cách nhau bằng dấu phẩy); không gợi ý được thì báo không có:

```plaintext
Mở cổng: 30A12345 (XE1001)
Kiểm tra lại: 30AI2345 có thể là 30A12345 (XE1001)
Không có xe: 30A12347
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Nhiều kiểu viết.** `30a12345`, `30A-123.45`, `30A 12345` là một biển.

**Bẫy 2 — Biển sai dạng.** Chữ `O` thay số `0` ở mã tỉnh, thiếu số, hai chữ cái sê-ri, quá dài, chuỗi rỗng đều bị từ chối; biển 4 số cuối hợp lệ.

**Bẫy 3 — Nhầm hai ký tự.** `51F-BB8.12` khác `51F88812` ở **hai** vị trí: không gợi ý.

**Bẫy 4 — Nhầm ở chữ cái sê-ri, ký tự không thuộc cặp dễ nhầm.** `290-555.10` gợi ý `29D55510` (camera đọc `D` thành `0`); `30A-123.47` khác `30A12345` ở một ký tự nhưng `7` và `5` không phải cặp dễ nhầm: không gợi ý.

**Bẫy 5 — 100.000 biển.** Ghi 100.000 biển, tra cổng 50.000 lần và tìm gần đúng 50.000 lần: xong trong 3 giây; không được duyệt toàn bộ sổ để tìm gần đúng.

**Kịch bản chạy thử.** Chạy `python tra_bien_so.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
Đã ghi 30A12345 -> XE1001
Đã ghi 51F88812 -> XE1002
Đã ghi 30A12346 -> XE1003
Biển số đã có: 30A12345 (XE1001)
Biển số không hợp lệ: 3OA-111.11
Đã ghi 29D55510 -> XE1005
Mở cổng: 30A12345 (XE1001)
Không có xe: 51FBB812
Kiểm tra lại: 30AI2345 có thể là 30A12345 (XE1001)
Kiểm tra lại: 29055510 có thể là 29D55510 (XE1005)
Kiểm tra lại: 30A1234S có thể là 30A12345 (XE1001)
Không có xe: 30A12347
```

### 4. Yêu cầu

Bạn phụ trách trọn tính năng và phải thực hiện đủ ba phần:

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output: với từng hàm hoặc phương thức, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
- Thiết kế `find_similar`: thay vì so biển đọc được với mọi biển đã ghi, ta có thể sinh ra những biển nào để tra? Có bao nhiêu biển như vậy với biển 8 ký tự? Chi phí mỗi lần là bao nhiêu (Big-O theo độ dài biển và theo số xe)?
- Chạy tay `find_similar("30A-123.4S")` và `find_similar("51F-BB8.12")`: liệt kê từng vị trí, ký tự thay thế, biển sinh ra và kết quả tra. Vì sao biển thứ hai không có gợi ý?
- So sánh với cách duyệt mọi biển đã ghi và đếm số vị trí khác nhau: với 100.000 xe và 50.000 lần tra, mỗi cách tốn khoảng bao nhiêu phép so sánh?
- Bộ dữ liệu thử: lập bảng ít nhất 6 đầu vào phủ đủ 5 bẫy ở mục 3, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật của bài làm.
- Độ phức tạp: ghi Big-O thời gian và bộ nhớ phụ của từng hàm, phương thức theo kích thước dữ liệu, kèm lý do.

**(2) Triển khai code**

- Viết thân các hàm, phương thức còn trống trong `tra_bien_so.py`. Không đổi tên, tham số, thông báo; hàm, lớp ghi "Có sẵn" giữ nguyên; được thêm thuộc tính và hàm phụ.
- Không dùng `collections`; được dùng `dict`, `set`.
- Xử lý đủ 5 bẫy ở mục 3; `python tra_bien_so.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 6 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở những chỗ quyết định độ phức tạp.

**(3) Nghiên cứu mở rộng (viết vào mục cuối của `PHAN_TICH.md`, mức AI-1)**

- Tìm hiểu kỹ thuật **địa chỉ mở** (open addressing) với dò tuyến tính (linear probing), sẽ học ở IT-401: khi va chạm thì đặt khóa vào ô trống kế tiếp thay vì nối vào list của ô.
- Tạo `nghien_cuu.py`: cài một hàm đưa khóa vào bảng địa chỉ mở dò tuyến tính và đếm số lần dò trung bình khi tra lại mọi khóa; so với chaining (số so sánh trung bình như bài 19) ở hệ số tải 0,5; 0,75; 0,9; 0,99 trên bảng 10.007 ô với biển số ngẫu nhiên.
- Kết luận: vì sao bảng địa chỉ mở phải giữ hệ số tải thấp hơn chaining? Hệ số tải nào thì dò tuyến tính bắt đầu tệ rõ rệt? Ghi nguồn đã đọc.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session13_Ex20`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-13-bang-bam/bai-20 rồi chép các tệp vào kho: `tra_bien_so.py`, `test_tra_bien_so.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `tra_bien_so.py`.
4. Mức AI của bài: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
