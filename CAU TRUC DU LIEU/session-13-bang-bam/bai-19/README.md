# Chọn hàm băm cho sổ xe theo biển số của bãi xe Xanh SM

### 1. Bối cảnh & Vấn đề

![Trước khi chọn hàm băm cho sổ xe, nhóm nền tảng đo xem hàm nào rải hàng chục nghìn biển số đều nhất.](minh_hoa.png)

*Trước khi chọn hàm băm cho sổ xe, nhóm nền tảng đo xem hàm nào rải hàng chục nghìn biển số đều nhất.*

Các bãi xe của Xanh SM ghi nhận xe ra vào bằng **biển số**. Nhóm nền tảng đang thiết kế sổ xe tra theo biển số, cài bằng bảng băm chaining, và cần trả lời một câu hỏi trước khi chọn hàm băm: **hàm băm nào rải biển số đều nhất** trên dữ liệu thật?

Biển số ở đây viết liền, ví dụ `29A12345`: hai chữ số mã tỉnh, một chữ cái sê-ri, năm chữ số. Biển số đọc từ camera có thể có chữ thường hoặc khoảng trắng, nên khóa phải được chuẩn hóa (bỏ khoảng trắng hai đầu, chữ in hoa) trước khi băm.

Ba hàm băm ứng viên có sẵn trong tệp: `hash_sum` (cộng mã ký tự), `hash_31` (hàm của bài học), `hash_prefix` (chỉ băm 3 ký tự đầu, vì một kỹ sư đề xuất "biển cùng tỉnh, cùng sê-ri nên nằm gần nhau"). Bạn viết một bảng băm nhận **hàm băm làm tham số**, và công cụ thống kê để so sánh ba hàm trên cùng dữ liệu.

Chỉ số "so sánh trung bình" đo chi phí tra một khóa **có trong bảng**: khóa đứng thứ i trong ô của nó cần i phép so sánh; lấy tổng của mọi khóa chia số khóa. Bảng lý tưởng có chỉ số gần 1.

### 2. Yêu cầu nghiệp vụ

**2.1. `ChainedTable(capacity, hash_func)`**: `capacity` nhỏ hơn 1 báo `ValueError("Số ô phải từ 1 trở lên")`; chỉ số ô của khóa là `hash_func(khóa) % capacity`.

**2.2. `put(key, value)`, `get(key, default=None)`**: như bài học (cập nhật không tăng số cặp), khóa được chuẩn hóa.

**2.3. `stats()`**: tuple `(số cặp, số ô đang dùng, ô dài nhất, so sánh trung bình)`, trung bình làm tròn 2 chữ số; bảng rỗng là `(0, 0, 0, 0)`.

**2.4. `compare_lines(keys, capacity)`**: mỗi hàm băm có sẵn một dòng, theo thứ tự `hash_sum`, `hash_31`, `hash_prefix`:

```plaintext
hash_31: 4000 xe, 2577/4096 ô dùng, dài nhất 4, so sánh trung bình 1.44
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Biển số trùng, viết khác kiểu.** ` 29a00037 ` và `29A00037` là một xe: không tăng số cặp.

**Bẫy 2 — Hoán vị chữ số.** `29A12345`, `29A54321`, `29A13254` cùng một ô với `hash_sum` (ô dài nhất 3) nhưng nằm ở ba ô khác nhau với `hash_31` trên bảng 256 ô.

**Bẫy 3 — Hàm băm chỉ xem một phần khóa.** 500 biển cùng tỉnh, cùng sê-ri với `hash_prefix`: mọi xe vào một ô.

**Bẫy 4 — Bảng rỗng, số ô sai.** Thống kê bảng rỗng không chia cho 0; `capacity = 0` bị từ chối.

**Bẫy 5 — 100.000 biển số.** Bảng 131.072 ô với `hash_31`: xong trong 3 giây, ô dài nhất không quá 12.

**Kịch bản chạy thử.** Chạy `python ham_bam_bien_so.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
hash_sum: 4000 xe, 49/4096 ô dùng, dài nhất 195, so sánh trung bình 61.69
hash_31: 4000 xe, 2577/4096 ô dùng, dài nhất 4, so sánh trung bình 1.44
hash_prefix: 4000 xe, 2/4096 ô dùng, dài nhất 3000, so sánh trung bình 1250.5
XE1001 không có (1, 1, 1, 1.0)
```

### 4. Yêu cầu

Bạn phụ trách trọn tính năng và phải thực hiện đủ ba phần:

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output: với từng hàm hoặc phương thức, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
- Thiết kế: vì sao truyền hàm băm làm tham số giúp so sánh công bằng? Tính tay chỉ số "so sánh trung bình" của một bảng 1 ô có 3 khóa.
- Chạy tay `hash_sum` và `hash_31` (lấy dư cho 256) với `29A12345` và `29A54321`. Với 64 ô, hai biển này có chung ô theo `hash_31` không? Điều đó nói gì về vai trò của số ô?
- Đọc ba dòng kết quả của kịch bản: hàm nào tốt nhất, hàm nào tệ nhất, vì sao? Đề xuất của kỹ sư về `hash_prefix` sai ở đâu?
- Bộ dữ liệu thử: lập bảng ít nhất 6 đầu vào phủ đủ 5 bẫy ở mục 3, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật của bài làm.
- Độ phức tạp: ghi Big-O thời gian và bộ nhớ phụ của từng hàm, phương thức theo kích thước dữ liệu, kèm lý do.

**(2) Triển khai code**

- Viết thân các hàm, phương thức còn trống trong `ham_bam_bien_so.py`. Không đổi tên, tham số, thông báo; hàm, lớp ghi "Có sẵn" giữ nguyên; được thêm thuộc tính và hàm phụ.
- Không dùng `dict`, `set`, `hash()` của Python trong `ChainedTable`.
- Xử lý đủ 5 bẫy ở mục 3; `python ham_bam_bien_so.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 6 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở những chỗ quyết định độ phức tạp.

**(3) Nghiên cứu mở rộng (viết vào mục cuối của `PHAN_TICH.md`, mức AI-1)**

- Tìm hiểu "hash flooding" (tấn công làm tràn bảng băm) và lý do Python từ phiên bản 3.3 ngẫu nhiên hóa `hash()` của chuỗi (biến môi trường `PYTHONHASHSEED`, PEP 456).
- Tạo `nghien_cuu.py`: chứng minh `hash_31("AO") == hash_31("B0")` (chữ O và số 0); ghép 12 khối "AO"/"B0" để được 4.096 khóa khác nhau có cùng `hash_31`; đo thời gian đưa 4.096 khóa này và 4.096 khóa thường vào `ChainedTable(8192, hash_31)`, in `stats()`; so với `dict` của Python trên cùng khóa tấn công.
- Kết luận gửi nhóm nền tảng: sổ xe nhận biển số từ camera và từ người dùng gõ tay; có nên dùng `hash_31` cố định cho dữ liệu người ngoài gửi vào không? Ghi nguồn đã đọc.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session13_Ex19`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-13-bang-bam/bai-19 rồi chép các tệp vào kho: `ham_bam_bien_so.py`, `test_ham_bam_bien_so.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `ham_bam_bien_so.py`.
4. Mức AI của bài: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
