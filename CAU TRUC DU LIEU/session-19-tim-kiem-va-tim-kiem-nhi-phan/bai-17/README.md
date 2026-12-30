# Chọn cách tra mã vận đơn cho máy quét ở kho GHN

### 1. Bối cảnh & Vấn đề

![Nhóm tranh luận tra tuần tự, nhị phân hay set; cần số liệu thật trước khi chọn cho mọi kho.](minh_hoa.png)

*Nhóm tranh luận tra tuần tự, nhị phân hay set; cần số liệu thật trước khi chọn cho mọi kho.*

Bạn là kỹ sư phần mềm trong nhóm nền tảng của Giao Hàng Nhanh (GHN).

Mỗi kho nhận một tệp **mã vận đơn** cần xử lý trong ngày, nạp từ nhiều nguồn: mã có thể viết thường, thừa khoảng trắng, lặp lại, có dòng trống. Máy quét ở cửa kho tra liên tục xem kiện có trong tệp không. Nhóm đang tranh luận nên dùng cách tra nào: **tuần tự** (Lesson 01, không cần chuẩn bị), **nhị phân** trên list đã xếp (Lesson 02, phải xếp một lần), hay **set** (bảng băm của Session 13, phải dựng một lần, tốn thêm bộ nhớ). Trưởng nhóm giao cho bạn hai việc: viết một công cụ chạy cùng một lô tra cứu bằng cả ba cách và báo cáo chi phí, rồi **nghiên cứu bằng số đo thật** để đưa ra khuyến nghị.

Quy ước đếm **bước**: tuần tự đếm mỗi lần so sánh một mã; nhị phân đếm mỗi lần xét `codes[mid]`, kể cả lần tìm thấy; set tính mỗi lần tra là 1 bước.

### 2. Yêu cầu nghiệp vụ

**2.1. `prepare(raw_codes)`**: chuẩn hóa từng mã bằng `normalize` (có sẵn), bỏ mã rỗng và mã trùng; trả `(list mã xếp tăng dần không trùng, số mã bị bỏ)`.

**2.2. `linear_lookup(codes, code)`**, **`binary_lookup(codes, code)`**: trả `(True/False, số bước)`. Nhị phân tự viết theo Lesson 02.

**2.3. `run_batch(raw_codes, queries, method)`**: tên cách tra không phân biệt hoa thường; ba tên hợp lệ ở `METHODS` (có sẵn). Chuẩn bị dữ liệu **một lần** cho cả lô, tra từng mã đã chuẩn hóa, trả một dòng:

```plaintext
nhị phân: 3/4 mã có, 9 bước, bỏ 2 mã trùng hoặc rỗng
Cách tra không hợp lệ: băm
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Dữ liệu bẩn.** `"gh10021 "` và `"GH10021"` là một mã; dòng trống bị bỏ; mã lặp chỉ giữ một. Số mã bị bỏ đếm cả dòng trống lẫn mã trùng.

**Bẫy 2 — Tên cách tra.** `"Nhị phân"` hợp lệ; tên lạ trả thông báo, không tra gì.

**Bẫy 3 — Rỗng.** Tệp rỗng: mọi lượt là không có, 0 bước với nhị phân; lô tra rỗng: `0/0 mã có, 0 bước`.

**Bẫy 4 — Ba cách cùng kết quả.** Trên mọi dữ liệu, ba cách cho cùng số mã có; số bước nhị phân không quá số bit của độ dài list.

**Bẫy 5 — Dữ liệu lớn.** 200.000 mã, 20.000 lượt: cách nhị phân và cách set mỗi cách xong trong **2 giây** (gồm cả bước chuẩn bị).

**Kịch bản chạy thử.** Chạy `python chon_cong_cu_tra.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
tuần tự: 3/4 mã có, 16 bước, bỏ 2 mã trùng hoặc rỗng
nhị phân: 3/4 mã có, 9 bước, bỏ 2 mã trùng hoặc rỗng
tập hợp: 3/4 mã có, 4 bước, bỏ 2 mã trùng hoặc rỗng
Cách tra không hợp lệ: băm
(['GH10021', 'GH10047', 'GH10052', 'GH10088', 'GH10160', 'GH10230'], 2)
```

### 4. Yêu cầu

Bạn phụ trách trọn tính năng và phải thực hiện đủ ba phần:

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của từng hàm, trong trường hợp thường và trong từng bẫy.
- Thiết kế `run_batch` theo bước và lưu đồ; giải thích vì sao chuẩn bị **một lần** cho cả lô chứ không chuẩn bị trong mỗi lượt.
- Chạy tay số bước của bốn lượt kịch bản với tuần tự và nhị phân trên list 6 mã đã chuẩn bị.
- Bộ dữ liệu thử: bảng ít nhất 6 đầu vào phủ đủ 5 bẫy, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật.
- Độ phức tạp theo n mã và q lượt cho cả ba cách, **tính cả chi phí chuẩn bị**: thời gian và bộ nhớ phụ.

**(2) Triển khai code**

- Viết thân các hàm trong `chon_cong_cu_tra.py`. Không đổi tên, tham số, thông báo; `METHODS`, `normalize` giữ nguyên; được thêm hàm phụ.
- Nhị phân tự viết; được dùng `sorted`, `set`; không sửa list vào.
- Xử lý đủ 5 bẫy; `python chon_cong_cu_tra.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 5 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở chỗ chuẩn bị dữ liệu và chỗ đếm bước.

**(3) Nghiên cứu mở rộng (viết vào mục cuối của `PHAN_TICH.md`, mức AI-1)**

- Tạo `nghien_cuu.py`: với n = 1.000, 10.000, 100.000 mã ngẫu nhiên, đo bằng `timeit` thời gian xếp, dựng set, một lượt tra tuần tự, một lượt tra nhị phân (được dùng `bisect`), một lượt tra set; đo bộ nhớ list và set bằng `sys.getsizeof`.
- Tính **điểm hòa vốn**: cần bao nhiêu lượt tra thì "xếp một lần rồi tra nhị phân" nhanh hơn "tra tuần tự mỗi lần"? Lập bảng theo n.
- Kết luận gửi nhóm: khi nào dùng cách nào (một lượt tra, vài lượt, hàng nghìn lượt; cần thêm tra theo khoảng mã như Lesson 04 thì sao). Ghi nguồn đã đọc.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session19_Ex17`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-19-tim-kiem-va-tim-kiem-nhi-phan/bai-17 rồi chép các tệp vào kho: `chon_cong_cu_tra.py`, `test_chon_cong_cu_tra.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `chon_cong_cu_tra.py`, tạo `nghien_cuu.py` cho phần nghiên cứu.
4. Mức AI của bài: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
