# Giới hạn lượt dùng mã khuyến mãi đợt Tết của Xanh SM

### 1. Bối cảnh & Vấn đề

![Hàng trăm nghìn khách áp mã trong vài phút: hệ thống phải đếm đúng lượt và chặn khách dùng lại.](minh_hoa.png)

*Hàng trăm nghìn khách áp mã trong vài phút: hệ thống phải đếm đúng lượt và chặn khách dùng lại.*

Bạn là kỹ sư phần mềm trong nhóm khuyến mãi của Xanh SM.

Mỗi mã khuyến mãi có **số lượt dùng tối đa** (ví dụ `XANH50` chỉ cho 2.000 khách đầu tiên), và **mỗi khách chỉ được dùng một mã một lần**. Đợt Tết, hàng trăm nghìn yêu cầu áp mã đổ về trong vài phút; nếu đếm lượt sai, công ty chi vượt ngân sách, còn nếu chặn nhầm, khách bỏ sang hãng khác.

Mã khuyến mãi và mã khách hàng có thể bị nhập chữ thường hoặc có khoảng trắng, nên phải chuẩn hóa bằng `normalize` (có sẵn) trước khi dùng. Mã khách trong bài là mã giả định.

Nhóm khuyến mãi theo dõi hai con số trên màn hình: số lượt còn lại của từng mã và số yêu cầu bị từ chối theo từng lý do. Vì vậy mỗi lần từ chối phải nói rõ lý do bằng đúng một trong các thông báo của đặc tả. Một yêu cầu bị từ chối không được làm thay đổi bất kỳ dữ liệu nào; ngược lại, một lần áp dụng thành công phải đồng thời trừ lượt và ghi nhận khách đã dùng mã, nếu chỉ làm một trong hai việc thì số liệu sẽ lệch.

### 2. Yêu cầu nghiệp vụ

**2.1. `add_code(code, max_uses)`**: thêm mã mới. Thông báo:

```plaintext
Đã thêm mã XANH50 (2 lượt)
Mã đã tồn tại: XANH50
Số lượt không hợp lệ: 0
```

**2.2. `use(customer, code)`**: khách dùng mã. Kiểm tra theo đúng thứ tự: mã có tồn tại không; khách đã dùng mã này chưa; mã còn lượt không. Chỉ khi áp dụng thành công mới trừ một lượt và ghi nhận khách đã dùng. Thông báo:

```plaintext
Áp dụng XANH50 cho KH001 (còn 1 lượt)
Mã không tồn tại: TET2026
KH001 đã dùng mã XANH50
Mã XANH50 đã hết lượt
```

**2.3. `remaining(code)`**: số lượt còn lại; mã không có thì trả `-1`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Một khách, một mã, một lần.** Cùng khách dùng lại cùng mã bị từ chối và không trừ lượt; cùng khách dùng **mã khác** thì vẫn được.

**Bẫy 2 — Hết lượt.** Lượt cuối cùng được dùng xong thì mọi yêu cầu sau đó báo hết lượt; số lượt không bao giờ âm.

**Bẫy 3 — Viết khác kiểu.** `kh001` với ` xanh50` là cùng khách `KH001`, cùng mã `XANH50`.

**Bẫy 4 — Thêm mã sai.** Thêm lại mã đã có (kể cả viết khác kiểu) không được ghi đè số lượt; số lượt nhỏ hơn 1 bị từ chối.

**Bẫy 5 — Đợt Tết.** 100.000 yêu cầu của 80.000 khách cho một mã 60.000 lượt: xong trong 2 giây, đúng 60.000 lần áp dụng.

**Kịch bản chạy thử.** Chạy `python luot_dung_ma.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
Đã thêm mã XANH50 (2 lượt)
Mã đã tồn tại: XANH50
Số lượt không hợp lệ: 0
Áp dụng XANH50 cho KH001 (còn 1 lượt)
KH001 đã dùng mã XANH50
Áp dụng XANH50 cho KH002 (còn 0 lượt)
Mã XANH50 đã hết lượt
Mã không tồn tại: TET2026
Còn lại: 0 -1
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output: với từng hàm hoặc phương thức, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
- Thiết kế giải pháp: cần lưu những gì để trả lời "mã còn mấy lượt" và "khách đã dùng mã này chưa" trong O(1) trung bình? Vì sao cặp (khách, mã) là tuple?
- Chạy tay sáu lệnh `use` của kịch bản: ghi số lượt còn lại và tập (khách, mã) đã dùng sau mỗi lệnh.
- Thứ tự kiểm tra trong `use` ảnh hưởng tới thông báo thế nào? Cho ví dụ một yêu cầu cho thông báo khác nhau nếu đổi thứ tự kiểm tra "đã dùng" và "hết lượt".
- Nếu lưu danh sách khách đã dùng bằng list cho mỗi mã, 100.000 yêu cầu tốn khoảng bao nhiêu phép so sánh?
- Viết thêm một kịch bản riêng: ba khách cùng dùng một mã 2 lượt, xen kẽ với một khách dùng lại mã của mình. Dự đoán từng thông báo trước khi chạy, rồi so với kết quả chạy thật.
- Bộ dữ liệu thử: lập bảng ít nhất 6 đầu vào phủ đủ 5 bẫy ở mục 3, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật của bài làm.
- Độ phức tạp: ghi Big-O thời gian và bộ nhớ phụ của từng hàm, phương thức theo kích thước dữ liệu, kèm lý do.

**(2) Triển khai code**

- Viết thân các hàm, phương thức còn trống trong `luot_dung_ma.py`. Không đổi tên, tham số, thông báo; hàm, lớp ghi "Có sẵn" giữ nguyên; được thêm thuộc tính và hàm phụ.
- Không dùng `collections`; được dùng `dict`, `set`, tuple.
- Xử lý đủ 5 bẫy ở mục 3; `python luot_dung_ma.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 6 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở những chỗ quyết định độ phức tạp.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session13_Ex12`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-13-bang-bam/bai-12 rồi chép các tệp vào kho: `luot_dung_ma.py`, `test_luot_dung_ma.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `luot_dung_ma.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
