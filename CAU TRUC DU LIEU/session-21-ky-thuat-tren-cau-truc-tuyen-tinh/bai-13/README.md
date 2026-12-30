# Lọc lượt bấm "Đặt phòng" bị lặp trong nhật ký trên iVIVU

### 1. Bối cảnh & Vấn đề

![Mạng chậm, khách bấm đặt phòng nhiều lần; hệ thống phải phân biệt bấm lặp với đặt lại thật.](minh_hoa.png)

*Mạng chậm, khách bấm đặt phòng nhiều lần; hệ thống phải phân biệt bấm lặp với đặt lại thật.*

Bạn là kỹ sư phần mềm trong nhóm đặt phòng của iVIVU, nền tảng đặt phòng khách sạn và tour trực tuyến.

Khi mạng chậm, khách hay bấm nút "Đặt phòng" nhiều lần. Mỗi lần bấm sinh một bản ghi `(mã khách, mã phòng, ngày nhận phòng)` trong nhật ký, theo đúng thứ tự máy chủ nhận được. Khách sạn phàn nàn vì bị giữ hai, ba phòng cho một khách. Nhóm cần lọc **lượt bấm lặp**: một bản ghi là bấm lặp khi **bản ghi cùng khóa gần nhất đứng trước nó cách không quá k vị trí** trong nhật ký. Cùng khóa nhưng cách xa hơn k thì là khách **đặt lại thật** (ví dụ đặt thêm phòng cho người thân vào buổi chiều), phải giữ.

Hàm `key_of` (có sẵn) chuẩn hóa một bản ghi thành khóa so sánh: `(" kh11", "p101 ", "12/03")` và `("KH11", "P101", "12/03")` là cùng khóa.

Nhật ký giờ cao điểm có 200.000 bản ghi và k được cấu hình tới 150.000. Cách vét cạn (với mỗi bản ghi, dò lại k bản ghi phía trước) tốn O(n·k). Nhóm dùng ý của Lesson 03, **duyệt một lượt và ghi nhớ bằng từ điển**, nhưng lần này giá trị ghi nhớ là **vị trí gần nhất** của mỗi khóa.

### 2. Yêu cầu nghiệp vụ

**2.1. `first_repeat_brute(records, k)`**: vét cạn làm bản đối chiếu. Trả `(i, j)` với j nhỏ nhất sao cho tồn tại bản ghi cùng khóa ở vị trí i, `0 < j - i <= k`; i là vị trí **gần j nhất**. Không có thì `None`.

**2.2. `first_repeat(records, k)`**: cùng kết quả với hàm trên, nhưng chỉ duyệt một lượt với từ điển.

**2.3. `repeats_within(records, k)`**: list mọi vị trí j (tăng dần) là lượt bấm lặp. Bản ghi bị coi là bấm lặp **vẫn được ghi nhớ** là vị trí gần nhất của khóa đó: bấm bốn lần liên tiếp với k = 1 thì ba lần sau đều là bấm lặp.

**2.4. `clean(records, k)`**: list **mới** gồm các bản ghi không phải bấm lặp, giữ thứ tự; list gốc không đổi.

**2.5. `repeat_line(records, k)`**: `k = 2: 2 lượt bấm lặp ở dòng 3, 9; giữ 7/9 bản ghi` (dòng đếm từ 1) hoặc `k = 0: không có lượt bấm lặp; giữ 9/9 bản ghi`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Vị trí gần nhất, không phải vị trí đầu tiên.** Một khóa xuất hiện ở vị trí 0, 5, 7 với k = 3: bản ghi 5 cách bản ghi 0 năm vị trí (đặt thật), nhưng bản ghi 7 cách bản ghi 5 chỉ hai vị trí (bấm lặp). Từ điển chỉ nhớ vị trí đầu tiên sẽ bỏ sót.

**Bẫy 2 — Khác ngày là đặt thật.** Cùng khách, cùng phòng nhưng khác ngày nhận phòng là hai khóa khác nhau.

**Bẫy 3 — k bằng 0, k âm, nhật ký rỗng.** k = 0: không bản ghi nào là bấm lặp. k âm: cả ba hàm tìm kiếm báo `ValueError("k không được âm")`. Nhật ký rỗng: `[]` hoặc `None`.

**Bẫy 4 — Không sửa nhật ký gốc.** `clean` trả list mới; nhật ký gốc còn dùng để đối soát với khách sạn.

**Bẫy 5 — Dữ liệu lớn.** 200.000 bản ghi, k = 150.000: `repeats_within` xong trong **2 giây**.

**Kịch bản chạy thử.** Chạy `python bam_lap_dat_phong.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
k = 2: 2 lượt bấm lặp ở dòng 3, 9; giữ 7/9 bản ghi
k = 3: 4 lượt bấm lặp ở dòng 3, 5, 7, 9; giữ 5/9 bản ghi
k = 5: 5 lượt bấm lặp ở dòng 3, 5, 7, 8, 9; giữ 4/9 bản ghi
k = 1: 1 lượt bấm lặp ở dòng 9; giữ 8/9 bản ghi
k = 0: không có lượt bấm lặp; giữ 9/9 bản ghi
(0, 2) (7, 8) None
5 ('KH07', 'P204', '12/03')
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ ba phần sau:

**(1) Phân tích đa giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của từng hàm trong trường hợp thường và trong từng bẫy.
- Trình bày **hai giải pháp**: vét cạn dò lại k bản ghi phía trước, và duyệt một lượt với từ điển "khóa → vị trí gần nhất". Mỗi giải pháp có ý tưởng, các bước (B1, B2, …) và bảng chạy tay trên chín bản ghi của kịch bản với k = 2.
- Chỉ ra phần việc lặp thừa của vét cạn và thông tin nào cần ghi nhớ để bỏ nó. Giải thích vì sao phải cập nhật vị trí **sau mỗi bản ghi**, kể cả bản ghi bị coi là bấm lặp.

**(2) So sánh và lựa chọn**

- Bảng so sánh hai giải pháp theo 5 tiêu chí: thời gian (Big-O theo n và k), bộ nhớ phụ, độ dễ đọc, độ dễ kiểm thử, mức phù hợp với nhật ký 200.000 bản ghi.
- Ước lượng số phép so của vét cạn với n = 200.000, k = 150.000; kết luận giải pháp dùng cho bản chạy thật và vai trò của giải pháp còn lại.

**(3) Thiết kế và triển khai**

- Viết thân các hàm còn trống trong `bam_lap_dat_phong.py`. Không đổi tên, tham số, chuỗi thông báo; hàm ghi "Có sẵn" giữ nguyên.
- `first_repeat` và `repeats_within` chỉ có một vòng lặp qua nhật ký; `clean` không dùng `in` trên list vị trí (đổi sang tập hợp trước).
- Xử lý đủ 5 bẫy; `python bam_lap_dat_phong.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 7 test có sẵn.
- Bộ dữ liệu thử trong `PHAN_TICH.md`: ít nhất 6 đầu vào phủ đủ 5 bẫy, ghi kết quả mong đợi và kết quả thật của cả hai giải pháp.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session21_Ex13`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-21-ky-thuat-tren-cau-truc-tuyen-tinh/bai-13 rồi chép các tệp vào kho: `bam_lap_dat_phong.py`, `test_bam_lap_dat_phong.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `bam_lap_dat_phong.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
