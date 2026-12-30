# Công cụ phân tích bảng số đo ở Viettel

### 1. Bối cảnh & Vấn đề

![Hàm tra cước của Viettel chạy lâu dần khi số thuê bao trong lô tăng gấp đôi](minh_hoa.png)

*Hàm tra cước của Viettel chạy lâu dần khi số thuê bao trong lô tăng gấp đôi*

Nhóm tính cước của **Viettel** đo một hàm tra cước ở các lô 1.000, 2.000, 4.000 và 8.000 thuê bao: 2,1 ms; 8,3 ms; 33,5 ms; 133 ms. Lô thật cuối tháng có 64.000 thuê bao. Câu hỏi cần trả lời: **khi n gấp đôi thì thời gian tăng mấy lần**, và lô 64.000 mất bao lâu.

Chị Lan cần một công cụ tính **tỉ lệ** giữa hai dòng liền nhau, kết luận nhóm độ phức tạp, cảnh báo khi số đo dao động và dự đoán thời gian ở kích thước lớn hơn.

Bạn xây dựng **"Viettel Timing Table CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_rows()` gồm 4 dòng `(n, thời gian ms)`. Kết luận của `guess` theo tỉ lệ trung bình:

| Tỉ lệ trung bình | Kết luận |
|---|---|
| dưới 1.5 | `O(1) hoặc O(log n)` |
| từ 1.5 đến dưới 3 | `O(n) hoặc O(n log n)` |
| từ 3 đến dưới 6 | `O(n²)` |
| từ 6 trở lên | `O(n³) hoặc lớn hơn` |

- **Chức năng 1 — Xem bảng số đo**: mỗi dòng `<k>. n = <n> | <thời gian> | tỉ lệ <r>` (dòng đầu ghi `-`, tỉ lệ 2 chữ số thập phân), cuối cùng `Có <n> dòng số đo`.

- **Chức năng 2 — Thêm số đo**: nhập `<n> <thời gian ms>`; phần thập phân được viết dấu phẩy; n phải **gấp đôi** n của dòng cuối (bảng trống nhận n bất kỳ). In `Đã thêm dòng <k>: n = <n>, <thời gian>`.

- **Chức năng 3 — Kết luận độ phức tạp** (cần ít nhất 3 dòng): in `Tỉ lệ trung bình <r>: <kết luận>`; nếu tỉ lệ lớn nhất và nhỏ nhất chênh nhau quá 0.5 thì in thêm `Cảnh báo: các tỉ lệ chênh nhau <d>, nên đo lại`.

- **Chức năng 4 — Dự đoán thời gian** ở n dòng cuối nhân 2, 4, 8, …: thời gian dòng cuối nhân tỉ lệ trung bình mũ số lần gấp đôi. In `Dự đoán n = <n>: <thời gian> (tỉ lệ trung bình <r>, gấp đôi <j> lần)`.

- **Chức năng 5 — Xóa bảng**: in `Đã xóa bảng số đo`. **Chức năng 6 — Thoát**: in `Bảng có <n> dòng số đo. Tạm biệt!`.

Thông báo lỗi (in sau `Lỗi: `): `Số đo gồm kích thước và thời gian (ms)`, `Kích thước phải là số nguyên từ 1 đến 100000000`, `Thời gian phải là số lớn hơn 0 và không quá 3600000`, `Kích thước phải gấp đôi dòng trước: cần <n>`, `Cần ít nhất 3 dòng số đo`, `Kích thước dự đoán phải bằng <n dòng cuối> nhân 2, 4, 8, ...`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== VIETTEL - BẢNG SỐ ĐO HÀM TRA CƯỚC =====
1. Xem bảng số đo
2. Thêm số đo
3. Kết luận độ phức tạp
4. Dự đoán thời gian
5. Xóa bảng để đo hàm khác
6. Thoát
Chọn chức năng (1-6): 1
1. n = 1000 | 2.1 ms | tỉ lệ -
2. n = 2000 | 8.3 ms | tỉ lệ 3.95
3. n = 4000 | 33.5 ms | tỉ lệ 4.04
4. n = 8000 | 133.0 ms | tỉ lệ 3.97
Có 4 dòng số đo

[menu chính]
Chọn chức năng (1-6): 3
Tỉ lệ trung bình 3.99: O(n²)

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Chưa đủ số đo.** Dưới 3 dòng: chưa kết luận, chưa dự đoán.

**Bẫy 2 — Kích thước không gấp đôi.** Sau dòng 16.000 mà nhập 30.000: từ chối, nêu kích thước cần nhập.

**Bẫy 3 — Số đo dao động.** Ba tỉ lệ 2,11; 1,95; 3,78 có trung bình 2,61 nhưng chênh nhau 1,84: vẫn in kết luận, kèm cảnh báo.

**Bẫy 4 — Đúng mốc.** Tỉ lệ đúng bằng 1.5, 3, 6 thuộc nhóm phía trên.

**Bẫy 5 — Thời gian sai.** `0`, số âm, chữ, `nan`: từ chối, bảng không đổi.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Bảng chạy tay: ba tỉ lệ của dữ liệu mẫu, tỉ lệ trung bình, kết luận, thời gian dự đoán ở 16.000 và 64.000 (ghi phép tính).
- Vì sao gấp đôi n mà thời gian tăng khoảng 4 lần thì hàm là O(n²).
- Vì sao không kết luận từ một số đo; ba nguyên nhân làm tỉ lệ dao động khi đo thật và cách giảm.

**(2) Triển khai code**

- Viết các hàm trong `bang_do.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session24_TH05`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-24-thuc-hanh-cli/bai-05 rồi chép các tệp vào kho: `bang_do.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
