# Tìm kiếm nhị phân đệ quy cho thư viện tra cứu chung của GHN

### 1. Bối cảnh & Vấn đề

![Đồng nghiệp đề xuất viết tìm nhị phân bằng đệ quy; bản lát cắt gọn hơn nhưng liệu có nhanh không?](minh_hoa.png)

*Đồng nghiệp đề xuất viết tìm nhị phân bằng đệ quy; bản lát cắt gọn hơn nhưng liệu có nhanh không?*

Bạn là kỹ sư phần mềm trong nhóm thư viện dùng chung của Giao Hàng Nhanh (GHN).

Nhóm đang gom các hàm tra cứu vào một thư viện chung cho mọi ứng dụng. Một đồng nghiệp đề xuất viết tìm kiếm nhị phân bằng **đệ quy** (Session 03) vì "khớp với giải thuật bằng lời": đoạn rỗng thì không có; xét phần tử giữa; bằng thì xong; nhỏ hơn thì **tìm tiếp trên nửa phải**, lớn hơn thì **tìm tiếp trên nửa trái**. Mỗi lời gọi đệ quy giải bài toán nhỏ hơn ít nhất một nửa, nên độ sâu đệ quy chỉ khoảng log n, không gặp `RecursionError` như các bài đệ quy duyệt từng phần tử.

Có hai cách viết. Cách **chỉ số** truyền `lo`, `hi` vào lời gọi đệ quy, list không đổi. Cách **lát cắt** gọi đệ quy trên `codes[:mid]` hoặc `codes[mid + 1:]`, nhìn gọn hơn, nhưng vị trí tìm được trong lát cắt bên phải **lệch** so với list gốc, và mỗi lát cắt tạo list mới. Trưởng nhóm yêu cầu cài cả hai, kiểm thử kỹ, rồi nghiên cứu bằng số đo để quyết định đưa bản nào vào thư viện.

### 2. Yêu cầu nghiệp vụ

**2.1. `search_rec(codes, code, lo=0, hi=None)`**: vị trí của `code` hoặc `None`; đệ quy theo chỉ số, `hi = None` nghĩa là `len(codes) - 1`. Không dùng vòng lặp, không cắt list.

**2.2. `search_rec_count(codes, code, lo=0, hi=None)`**: như 2.1 nhưng trả `(vị trí hoặc None, số lần gọi)`, đếm cả lần gọi đầu và lần gặp đoạn rỗng.

**2.3. `search_slice(codes, code)`**: đệ quy trên lát cắt; vị trí trả về phải là vị trí trong **list gốc**.

**2.4. `max_calls(n)`**: số lần gọi nhiều nhất của 2.2 trên list n phần tử; bằng số chữ số nhị phân của n cộng 1 (gợi ý: `int.bit_length`).

Mọi hàm chỉ dùng điều kiện cơ sở và lời gọi đệ quy; không dùng `while`, `for`, `in`, `index()`, `bisect`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Lệch vị trí ở lát cắt phải.** Tìm `GH10230` (mã cuối) bằng `search_slice` phải trả 7, không phải vị trí trong lát cắt cuối cùng.

**Bẫy 2 — Trường hợp cơ sở.** List rỗng, list một phần tử, mã không có: không đệ quy vô hạn, không `IndexError`.

**Bẫy 3 — Số lần gọi.** Đếm đúng cả lần gặp đoạn rỗng; với mọi n và mọi mã, số lần gọi không vượt `max_calls(n)`.

**Bẫy 4 — Mọi vị trí.** Tìm từng mã của list phải ra đúng vị trí của nó ở cả hai bản.

**Bẫy 5 — Dữ liệu lớn.** List 1.000.000 mã: không `RecursionError`, số lần gọi không quá 21.

**Kịch bản chạy thử.** Chạy `python tim_de_quy.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
GH10230 | 7 7 (7, 4)
GH10021 | 0 0 (0, 3)
GH10100 | None None (None, 4)
Gọi nhiều nhất: [1, 2, 5, 11, 21]
1.000.000 mã: (999999, 20) (None, 21)
```

### 4. Yêu cầu

Bạn phụ trách trọn tính năng và phải thực hiện đủ ba phần:

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của từng hàm, trong trường hợp thường và trong từng bẫy.
- Viết rõ trường hợp cơ sở và bước đệ quy của `search_rec`; chứng minh hàm luôn dừng. Vẽ cây lời gọi khi tìm `GH10230`.
- Chạy tay `search_slice(codes, "GH10230")`: ghi lát cắt, `mid`, giá trị trả về ở mỗi tầng và phép cộng bù.
- Giải thích công thức `max_calls(n)`; tính cho n = 8, 1.000, 1.000.000.
- Bộ dữ liệu thử: bảng ít nhất 6 đầu vào phủ đủ 5 bẫy, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật.
- Độ phức tạp thời gian và bộ nhớ (kể cả ngăn xếp lời gọi) của ba cách: vòng lặp (Lesson 02), đệ quy chỉ số, đệ quy lát cắt.

**(2) Triển khai code**

- Viết thân các hàm trong `tim_de_quy.py`. Không đổi tên, tham số; được thêm hàm phụ.
- Chỉ dùng đệ quy; không vòng lặp, không `in`, `index()`, `bisect`.
- Xử lý đủ 5 bẫy; `python tim_de_quy.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 5 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở trường hợp cơ sở và chỗ cộng bù vị trí.

**(3) Nghiên cứu mở rộng (viết vào mục cuối của `PHAN_TICH.md`, mức AI-1)**

- Tạo `nghien_cuu.py`: với n = 1.000, 10.000, 100.000, 1.000.000, đo bằng `timeit` thời gian một lượt tra của bản vòng lặp, đệ quy chỉ số, đệ quy lát cắt.
- Giải thích vì sao bản lát cắt chậm dần theo n dù chỉ khoảng log n lần gọi (gợi ý: chi phí tạo lát cắt). Tính tổng số phần tử được chép trong một lượt tra.
- Kết luận gửi nhóm: đưa bản nào vào thư viện chung, vì sao; khi nào đệ quy vẫn đáng dùng. Ghi nguồn đã đọc.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session19_Ex19`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-19-tim-kiem-va-tim-kiem-nhi-phan/bai-19 rồi chép các tệp vào kho: `tim_de_quy.py`, `test_tim_de_quy.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `tim_de_quy.py`, tạo `nghien_cuu.py` cho phần nghiên cứu.
4. Mức AI của bài: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
