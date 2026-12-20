# Thứ tự lấy hàng theo mức ưu tiên ở kho Lazada

### 1. Bối cảnh & Vấn đề

![Đơn Hỏa tốc mới đến phải lên đầu danh sách lấy hàng ngay, dù danh sách đã có hàng nghìn đơn.](minh_hoa.png)

*Đơn Hỏa tốc mới đến phải lên đầu danh sách lấy hàng ngay, dù danh sách đã có hàng nghìn đơn.*

Bạn là kỹ sư phần mềm trong nhóm vận hành kho của Lazada.

Ở kho phân loại, nhân viên lấy hàng theo một **danh sách thứ tự** in ra màn hình. Mỗi đơn có mã (ví dụ `LZ1003`), **mức ưu tiên** (`Hỏa tốc`, `Nhanh`, `Tiêu chuẩn`) và **giờ đặt** dạng `HH:MM`. Đơn đến liên tục cả ngày; phần lớn thời gian danh sách **đã gần đúng thứ tự**, chỉ vài đơn mới (thường là đơn Hỏa tốc) được thêm vào cuối. Dữ liệu đến từ nhiều cửa hàng nên có đơn ghi mức ưu tiên viết thường, thừa khoảng trắng, hoặc giờ sai dạng.

Một đơn Hỏa tốc được lấy hàng chậm 15 phút là trễ cam kết giao trong 2 giờ, và Lazada phải hoàn phí vận chuyển cho khách; vì vậy danh sách phải đúng thứ tự ngay khi có đơn mới, kể cả lúc cao điểm.

Quy tắc thứ tự lấy hàng:

1. Mức ưu tiên: Hỏa tốc trước Nhanh, Nhanh trước Tiêu chuẩn.
2. Cùng mức: đặt **sớm hơn** lấy trước.
3. Cùng mức, cùng giờ: **mã nhỏ hơn** (so sánh chuỗi) lấy trước.

Bạn **tự chọn** một trong ba thuật toán đã học (Selection, Bubble, Insertion sort) để xếp, và phải giải thích lựa chọn dựa trên loại dữ liệu (Lesson 04). Không dùng `sort()`, `sorted()`.

### 2. Yêu cầu nghiệp vụ

**2.1. `priority_rank(label)`**: hạng 0, 1, 2 của `Hỏa tốc`, `Nhanh`, `Tiêu chuẩn`; không phân biệt chữ hoa thường, bỏ khoảng trắng hai đầu; nhãn khác trả về `-1`.

**2.2. `time_to_minutes(text)`**: đổi `HH:MM` ra số phút từ 0 giờ (`08:05` là 485). Hợp lệ khi đúng hai chữ số giờ, hai chữ số phút, giờ 00 đến 23, phút 00 đến 59; sai trả về `-1`.

**2.3. `dispatch_order(orders)`**: `orders` là list các bộ `(mã, mức ưu tiên, giờ)`. Trả về list dòng: trước hết các đơn hợp lệ theo thứ tự lấy hàng, dạng `LZ1003 | Hỏa tốc | 08:40` (mức ưu tiên in đúng chính tả chuẩn); sau đó các đơn bị bỏ qua, **theo thứ tự nhận**:

```plaintext
Bỏ qua LZ1005: mức ưu tiên 'Siêu tốc' không hợp lệ
Bỏ qua LZ1007: giờ '25:10' không hợp lệ
```

Kiểm tra mức ưu tiên trước, rồi mới kiểm tra giờ. Không có đơn nào thì trả về `["Không có đơn"]`. Không sửa list `orders`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Nhãn viết khác kiểu.** `" hỏa tốc "`, `"NHANH"` là nhãn hợp lệ; dòng kết quả in `Hỏa tốc`, `Nhanh`.

**Bẫy 2 — Dữ liệu sai.** `Siêu tốc`, chuỗi rỗng, `24:00`, `8:05`, `07:60`, `ab:cd` đều không hợp lệ; đơn sai không làm mất đơn hợp lệ nào.

**Bẫy 3 — Trùng mức và trùng giờ.** Ba đơn Hỏa tốc cùng `08:40` phải theo mã tăng dần, bất kể thứ tự nhận.

**Bẫy 4 — Không sửa dữ liệu nguồn.** Sau khi gọi hàm, `orders` giữ nguyên; danh sách rỗng trả về `["Không có đơn"]`.

**Bẫy 5 — 5.000 đơn gần xếp xong.** 5.000 đơn Tiêu chuẩn đã đúng thứ tự, thêm 3 đơn Hỏa tốc ở cuối: hàm phải xong trong **1 giây** và đưa 3 đơn Hỏa tốc lên đầu. Thuật toán chọn sai sẽ không đạt bẫy này.

**Kịch bản chạy thử.** Chạy `python dieu_phoi.py` phải in ra đúng:

```plaintext
LZ0999 | Hỏa tốc | 08:40
LZ1003 | Hỏa tốc | 08:40
LZ1006 | Hỏa tốc | 08:40
LZ1004 | Nhanh | 07:55
LZ1002 | Nhanh | 08:20
LZ1001 | Tiêu chuẩn | 08:05
Bỏ qua LZ1005: mức ưu tiên 'Siêu tốc' không hợp lệ
Bỏ qua LZ1007: giờ '25:10' không hợp lệ
['Không có đơn']
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của ba hàm: kiểu dữ liệu đầu vào, giá trị trả về trong trường hợp thường và trong từng bẫy.
- Thiết kế: đổi mỗi đơn hợp lệ thành dữ liệu gì để so sánh hai đơn theo đủ ba quy tắc chỉ bằng một phép so sánh? Viết bằng lời và mã giả.
- Chọn thuật toán: với mỗi thuật toán đã học, ước lượng số phép so sánh trên dữ liệu của Bẫy 5 (n = 5.003, ba phần tử nhỏ nhất ở cuối). Chọn một và nêu lý do. Bubble sort có cờ dừng sớm có nhanh trong trường hợp này không, vì sao?
- Giải thuật `dispatch_order` từng bước (B1, B2, …) và lưu đồ.
- Chạy tay kịch bản chạy thử: ghi list đơn hợp lệ sau mỗi lượt xếp.
- Bộ dữ liệu thử: bảng ít nhất 6 đầu vào phủ đủ 5 bẫy, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật.
- Độ phức tạp: Big-O thời gian (tốt nhất, xấu nhất) và bộ nhớ phụ của `dispatch_order`, kèm lý do.

**(2) Triển khai code**

- Viết thân các hàm trong `dieu_phoi.py`. Không đổi tên, tham số, thông báo; được thêm hàm phụ.
- Không dùng `sort()`, `sorted()`.
- Xử lý đủ 5 bẫy; `python dieu_phoi.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 5 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở chỗ quyết định độ phức tạp.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session15_Ex10`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-15-sap-xep-co-ban/bai-10 rồi chép các tệp vào kho: `dieu_phoi.py`, `test_dieu_phoi.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `dieu_phoi.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
