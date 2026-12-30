# Công cụ chạy bảng test điểm thưởng của Co.opmart

### 1. Bối cảnh & Vấn đề

![Bản mới của hàm tính điểm thưởng Co.opmart chờ kiểm thử trước ngày khuyến mãi](minh_hoa.png)

*Bản mới của hàm tính điểm thưởng Co.opmart chờ kiểm thử trước ngày khuyến mãi*

Thẻ thành viên **Co.opmart** tích điểm theo hóa đơn: mỗi 10.000đ được 1 điểm, hóa đơn **từ 500.000đ** được nhân đôi điểm, hóa đơn 0đ (đổi quà) được 0 điểm. Một nhóm khác vừa viết lại hàm tính điểm (`points_v2`) và báo "đã thử vài hóa đơn, kết quả đúng". Chị Lan ở bộ phận kiểm thử cần một **bảng test** chạy lại được: mỗi dòng một số tiền và điểm mong đợi, sai dòng nào biết ngay dòng đó.

Bảng hiện có 5 dòng và **chưa có dòng nào đứng đúng ở mốc 500.000đ**: bảng thiếu dòng biên thì bản lỗi vẫn lọt.

Bạn xây dựng **"Co.opmart Test Table CLI"**: xem bảng, thêm dòng test, chạy bảng với bản đang chạy (`points_v1`, đã đúng) và với bản mới.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_cases()` gồm 5 dòng `(số tiền, điểm mong đợi)`. Hai bản `points_v1`, `points_v2` có sẵn, **không sửa**.

- **Chức năng 1 — Xem bảng test**: mỗi dòng `<k>. <số tiền> -> <điểm> điểm`, cuối cùng `Có <n> dòng test`.

- **Chức năng 2 — Thêm dòng test**: nhập `<số tiền> <điểm mong đợi>` trên một dòng (số tiền từ 0 đến 100.000.000, được viết dấu chấm; điểm từ 0 đến 20.000). In `Đã thêm dòng <k>: <số tiền> -> <điểm> điểm`.

- **Chức năng 3, 4 — Chạy bảng** với bản đang chạy hoặc bản mới: mỗi dòng in `<k>. <số tiền> | mong đợi <điểm> | thực tế <kết quả> | ĐẠT` (hoặc `SAI`), rồi dòng tổng kết `<tên bản>: <đạt>/<tổng> dòng đạt`, thêm `, dòng sai đầu tiên: <số tiền>` khi có dòng sai. Phần in đã có sẵn trong `show_run`; bạn viết `run_table` và `summary`.

- **Chức năng 5 — Thoát**: in `Bảng có <n> dòng test. Tạm biệt!`.

Thông báo lỗi (in sau `Lỗi: `): `Dòng test gồm số tiền và điểm mong đợi`, `Số tiền phải là số nguyên từ 0 đến 100000000`, `Điểm mong đợi phải là số nguyên từ 0 đến 20000`, `Số tiền đã có trong bảng: <số tiền>`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== CO.OPMART - BẢNG TEST ĐIỂM THƯỞNG =====
1. Xem bảng test
2. Thêm dòng test
3. Chạy bảng với bản đang chạy
4. Chạy bảng với bản mới
5. Thoát
Chọn chức năng (1-5): 1
1. 0đ -> 0 điểm
2. 9.999đ -> 0 điểm
3. 10.000đ -> 1 điểm
4. 250.000đ -> 25 điểm
5. 499.999đ -> 49 điểm
Có 5 dòng test

[menu chính]
Chọn chức năng (1-5): 4
1. 0đ | mong đợi 0 | thực tế lỗi ValueError | SAI
2. 9.999đ | mong đợi 0 | thực tế 0 | ĐẠT
3. 10.000đ | mong đợi 1 | thực tế 1 | ĐẠT
4. 250.000đ | mong đợi 25 | thực tế 25 | ĐẠT
5. 499.999đ | mong đợi 49 | thực tế 49 | ĐẠT
Bản mới: 4/5 dòng đạt, dòng sai đầu tiên: 0đ

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Hàm được kiểm thử báo lỗi.** `points_v2(0)` báo `ValueError`. Công cụ không được dừng: dòng đó ghi thực tế là `lỗi ValueError`, tính là `SAI`, các dòng sau vẫn chạy.

**Bẫy 2 — Bảng thiếu dòng biên.** Bỏ dòng 0đ đi thì bản mới đạt cả bốn dòng còn lại dù vẫn sai. Thêm dòng `500000 100` mới làm lộ lỗi ở mốc nhân đôi.

**Bẫy 3 — Dòng test viết sai.** Dòng `10000 2` sai ngay với bản đang chạy: phải nghi ngờ dòng test trước khi nghi ngờ mã.

**Bẫy 4 — Số tiền trùng.** `500.000` và `500000` là một số tiền; dòng trùng bị từ chối, bảng không đổi.

**Bẫy 5 — Bảng lớn.** 20.000 lần thêm và một bảng 100.000 dòng phải xong trong 2 giây: kiểm tra trùng không được duyệt lại cả bảng.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Bảng chạy tay: kết quả của `points_v1` và `points_v2` với 0đ, 9.999đ, 10.000đ, 499.999đ, 500.000đ, 500.001đ; chỉ ra hai chỗ bản mới làm sai yêu cầu.
- Các nhóm biên của bài toán điểm thưởng (số nhỏ nhất, ngay dưới mốc, đúng mốc, ngay trên mốc) và dòng test ứng với từng nhóm.
- Vì sao `run_table` phải bắt lỗi của hàm được kiểm thử; vì sao tập `amounts` giúp kiểm tra trùng nhanh hơn duyệt list.

**(2) Triển khai code**

- Viết các hàm trong `bang_test.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session24_TH01`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-24-thuc-hanh-cli/bai-01 rồi chép các tệp vào kho: `bang_test.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
