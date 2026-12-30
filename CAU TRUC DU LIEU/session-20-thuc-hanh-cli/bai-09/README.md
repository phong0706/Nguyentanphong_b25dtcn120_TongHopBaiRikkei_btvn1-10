# Tối ưu sổ lịch khởi hành tour của Vietravel

### 1. Bối cảnh & Vấn đề

![Nhân viên Vietravel tìm tour gần nhất còn đủ chỗ](minh_hoa.png)

*Nhân viên Vietravel tìm tour gần nhất còn đủ chỗ*

Quầy tư vấn của **Vietravel** dùng sổ lịch khởi hành để tìm tour gần nhất còn đủ chỗ, đếm tour trong khoảng ngày và đặt chỗ. Bản cũ `SlowTourBook` (có sẵn) **đúng** nhưng mọi thao tác đều **duyệt từ đầu danh sách**. Mùa Tết, mỗi câu hỏi phải chờ vài giây.

Bạn viết lại thành `TourBook` dùng **tìm kiếm nhị phân** (Session 19) và từ điển (Session 13), cho **cùng kết quả và cùng thông báo lỗi** với bản cũ, kể cả thứ tự kiểm tra lỗi.

Bạn xây dựng **"Vietravel Departure Book CLI"**.

### 2. Yêu cầu nghiệp vụ

Một tour là `(ngày khởi hành, mã tour, số chỗ còn)`. Lịch xếp theo ngày, cùng ngày theo mã. `check_code`, `check_date`, `check_seats` có sẵn. Bản mới tự chọn cách lưu.

- **Chức năng 1 — Xem lịch tour**: `<ngày> | <mã> | còn <k> chỗ`.

- **Chức năng 2 — Thêm tour** (ngày, mã, số chỗ): in `Đã thêm <mã>`.

- **Chức năng 3 — Đặt chỗ**: in `Đặt xong, tour còn <k> chỗ`.

- **Chức năng 4 — Tìm tour gần nhất còn đủ chỗ** từ một ngày: `Tour gần nhất: <mã> ngày <ngày> (còn <k> chỗ)` hoặc `Không có tour phù hợp`.

- **Chức năng 5 — Đếm tour trong khoảng ngày** (gồm cả hai đầu): `Có <k> tour`.

- **Chức năng 6 — Đo bản cũ và bản mới**: n = 2.500, 5.000, 10.000 tour, 300 lượt (tìm tour, đếm tour, đặt 1 chỗ).

- **Chức năng 7 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `, giữ đúng như bản cũ): `Mã tour phải có dạng VT và 4 chữ số`, `Mã tour đã có: <mã>`, `Ngày phải có dạng YYYY-MM-DD`, `Số chỗ phải là số nguyên từ 1 đến 60`, `Không có tour: <mã>`, `Tour <mã> chỉ còn <k> chỗ`, `Khoảng ngày không hợp lệ: <từ> - <đến>`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== VIETRAVEL - LỊCH KHỞI HÀNH TOUR =====
1. Xem lịch tour
2. Thêm tour
3. Đặt chỗ
4. Tìm tour gần nhất còn đủ chỗ
5. Đếm tour trong khoảng ngày
6. Đo bản cũ và bản mới
7. Thoát
Chọn chức năng (1-7): 1
2027-01-05 | VT0001 | còn 0 chỗ
2027-01-05 | VT0003 | còn 12 chỗ
2027-01-12 | VT0004 | còn 4 chỗ
2027-01-19 | VT0002 | còn 20 chỗ
2027-01-26 | VT0005 | còn 2 chỗ
2027-02-02 | VT0006 | còn 30 chỗ

[menu chính]
Chọn chức năng (1-7): 4
Từ ngày: 2027-01-05
Số chỗ cần: 1
Tour gần nhất: VT0003 ngày 2027-01-05 (còn 12 chỗ)

[menu chính]
Chọn chức năng (1-7): 4
Từ ngày: 2027-01-28
Số chỗ cần: 31
Không có tour phù hợp

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 6 in dạng sau (máy soạn đề, Python 3.13.18):

```plaintext
n | bản cũ (ms) | bản mới (ms)
2500 | 45.6 | 1.9
5000 | 110.6 | 3.1
10000 | 404.7 | 5.4
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Tour hết chỗ ở đầu.** `VT0001` ngày 2027-01-05 còn 0 chỗ: tìm từ ngày đó phải ra `VT0003`.

**Bẫy 2 — Cùng thứ tự kiểm tra lỗi.** Thêm tour mã trùng với ngày sai và số chỗ sai: báo mã trùng trước, như bản cũ.

**Bẫy 3 — Không có tour phù hợp.** Từ sau ngày cuối, hoặc cần nhiều chỗ hơn mọi tour: `None`, không lỗi chỉ số.

**Bẫy 4 — Cùng kết quả với bản cũ.** Trên 60 chuỗi thao tác ngẫu nhiên có dữ liệu sai.

**Bẫy 5 — Mùa Tết.** 200.000 tour, 20.000 lượt trong 3 giây; `add`, `book`, `count_between` không duyệt danh sách.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Số bước của từng thao tác trong `SlowTourBook`; thiết kế `TourBook` (cấu trúc lưu, giải thuật từng thao tác) và Big-O mới; vì sao `next_tour` vẫn có thể phải đi qua nhiều tour (khi nào) và vì sao vẫn đúng.
- Lý do bản mới cho cùng kết quả và cùng lỗi (thứ tự kiểm tra, thứ tự cùng ngày); bảng số đo chức năng 6 trên máy bạn, ghi phiên bản Python.
- **Nghiên cứu mở rộng (AI-1):** `insort` tìm nhanh nhưng chèn vẫn O(n). Tìm hiểu cách "chia danh sách thành nhiều khối nhỏ" (ý tưởng của `SortedList` trong thư viện `sortedcontainers`); tạo thêm `nghien_cuu.py` (nộp cùng bài) tự cài một danh sách chia khối đơn giản và đo thời gian chèn 50.000 phần tử so với `insort`; ghi nguồn đã đọc.

**(2) Triển khai code**

- Viết các hàm trong `so_tour.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 5 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session20_TH09`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-20-thuc-hanh-cli/bai-09 rồi chép các tệp vào kho: `so_tour.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 cho phần viết mã; AI-1 cho phần nghiên cứu mở rộng (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
