# Sổ tài xế Xanh SM trên bảng băm tự cài

### 1. Bối cảnh & Vấn đề

![Nhân viên nhập mã tài xế bằng tay; sổ tài xế phải hiểu đúng mã, chặn mã sai và đếm tài xế sẵn sàng ngay lập tức.](minh_hoa.png)

*Nhân viên nhập mã tài xế bằng tay; sổ tài xế phải hiểu đúng mã, chặn mã sai và đếm tài xế sẵn sàng ngay lập tức.*

Bạn là kỹ sư phần mềm trong nhóm vận hành tài xế của Xanh SM.

Mỗi tuần có hàng trăm tài xế mới ký hợp đồng, và trong ca, mỗi tài xế đổi trạng thái hàng chục lần. Nhóm cần một **sổ tài xế** dùng `HashTable` tự mở rộng do nhóm tự cài (có sẵn trong tệp, đúng như Lesson 02, 03), không dùng `dict` của Python, để đội nền tảng kiểm soát được hàm băm và số ô của bảng.

Mã tài xế hợp lệ có dạng `TX` theo sau là **4 hoặc 5 chữ số**, ví dụ `TX1001`, `TX54321`. Nhân viên nhập mã bằng tay nên mã có thể có khoảng trắng hoặc chữ thường; mọi mã phải được chuẩn hóa bằng `normalize` (có sẵn) **trước** khi kiểm tra hay tra cứu. Tên tài xế trong bài là tên giả định.

Màn hình điều phối gọi `count_available()` **mỗi giây** để hiện số tài xế đang sẵn sàng, nên hàm này phải trả lời ngay, không được duyệt cả sổ.

Sổ tài xế là nguồn dữ liệu chung của nhiều bộ phận: điều phối đọc trạng thái để ghép khách, bộ phận an toàn tra tên tài xế khi có sự cố, bộ phận hợp đồng đăng ký tài xế mới. Một mã nhập sai lọt vào sổ (ví dụ `TX12A4`) sẽ không bao giờ được ghép chuyến, còn một tài xế bị đăng ký hai lần sẽ được trả lương hai lần. Vì vậy mọi lệnh đều trả về một dòng thông báo rõ ràng để nhân viên biết lệnh đã được thực hiện hay bị từ chối, và vì sao.

### 2. Yêu cầu nghiệp vụ

**2.1. `is_valid_code(code)`**: `True` nếu mã (đã chuẩn hóa) đúng dạng.

**2.2. `register(code, name)`**: đăng ký tài xế mới với trạng thái `Nghỉ`. Thông báo:

```plaintext
Đã đăng ký TX1001: Nguyễn Văn An
Mã không hợp lệ: TX12A4
Mã đã tồn tại: TX1001
```

**2.3. `set_status(code, status)`**: trạng thái hợp lệ là `Sẵn sàng`, `Đang chở khách`, `Nghỉ`. Kiểm tra trạng thái **trước**, rồi mới tra tài xế:

```plaintext
TX1001: Sẵn sàng
Trạng thái không hợp lệ: Bay
Không có tài xế TX9999
```

**2.4. `lookup(code)`**: `TX1002 | Trần Thị Bình | Đang chở khách` hoặc `Không có tài xế TX7777`.

**2.5. `count_available()`**: số tài xế đang `Sẵn sàng`, chi phí O(1).

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Mã viết khác kiểu.** `" tx1002 "`, `"Tx1002"` và `"TX1002"` là một tài xế; thông báo luôn in mã đã chuẩn hóa.

**Bẫy 2 — Đăng ký trùng.** Đăng ký lại mã đã có (kể cả viết khác kiểu) bị từ chối; tên cũ giữ nguyên.

**Bẫy 3 — Mã sai dạng.** Chuỗi rỗng, `TX`, `TX123`, `TX123456`, `TX12a4`, `AB1234` đều là `Mã không hợp lệ`.

**Bẫy 4 — Bộ đếm sẵn sàng.** Đặt `Sẵn sàng` hai lần liên tiếp cho cùng tài xế không được đếm hai lần; từ `Sẵn sàng` sang trạng thái khác phải giảm bộ đếm; lệnh bị từ chối không làm đổi bộ đếm.

**Bẫy 5 — 100.000 tài xế.** Đăng ký 100.000 tài xế, đổi trạng thái một nửa, gọi `count_available()` 100.000 lần: xong trong 3 giây.

**Kịch bản chạy thử.** Chạy `python so_tai_xe.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
Đã đăng ký TX1001: Nguyễn Văn An
Đã đăng ký TX1002: Trần Thị Bình
Mã đã tồn tại: TX1001
Mã không hợp lệ: TX12A4
TX1001: Sẵn sàng
TX1002: Sẵn sàng
TX1002: Đang chở khách
TX1001: Sẵn sàng
Không có tài xế TX9999
Trạng thái không hợp lệ: Bay
TX1002 | Trần Thị Bình | Đang chở khách / Không có tài xế TX7777
Đang sẵn sàng: 1
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output: với từng hàm hoặc phương thức, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
- Thiết kế giải pháp: giá trị lưu cho mỗi mã trong `HashTable` là gì để `set_status` sửa được trạng thái mà không cần `put` lại? Vẽ một ô của bảng sau khi đăng ký `TX1001`, `TX1002`.
- Chạy tay sáu lệnh `set_status` của kịch bản: ghi trạng thái từng tài xế và giá trị bộ đếm sau mỗi lệnh.
- Vì sao `count_available()` không được duyệt cả bảng? Nếu duyệt thì 100.000 lần gọi tốn bao nhiêu phép so sánh?
- Kiểm tra mã đã tồn tại trong `register` bằng cách nào để chi phí trung bình là O(1)? Vì sao phải chuẩn hóa trước khi kiểm tra?
- Bộ dữ liệu thử: lập bảng ít nhất 6 đầu vào phủ đủ 5 bẫy ở mục 3, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật của bài làm.
- Độ phức tạp: ghi Big-O thời gian và bộ nhớ phụ của từng hàm, phương thức theo kích thước dữ liệu, kèm lý do.

**(2) Triển khai code**

- Viết thân các hàm, phương thức còn trống trong `so_tai_xe.py`. Không đổi tên, tham số, thông báo; hàm, lớp ghi "Có sẵn" giữ nguyên; được thêm thuộc tính và hàm phụ.
- Dùng `HashTable` có sẵn để lưu tài xế; không dùng `dict`, `set` của Python cho sổ tài xế.
- Xử lý đủ 5 bẫy ở mục 3; `python so_tai_xe.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 6 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở những chỗ quyết định độ phức tạp.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session13_Ex09`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-13-bang-bam/bai-09 rồi chép các tệp vào kho: `so_tai_xe.py`, `test_so_tai_xe.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `so_tai_xe.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
