# Hệ thống bảng kê bưu phẩm trong ngày của Viettel Post

### 1. Bối cảnh & Vấn đề

![Nhân viên khai thác Viettel Post đối chiếu bảng kê từ nhiều bưu cục](minh_hoa.png)

*Nhân viên khai thác Viettel Post đối chiếu bảng kê từ nhiều bưu cục*

Trung tâm khai thác của **Viettel Post** ở Hà Nội nhận bưu phẩm từ nhiều bưu cục. Mỗi bưu cục tự ghi bưu phẩm theo **giờ nhận** nên danh sách của từng bưu cục luôn đã xếp. Trung tâm cần một **bảng kê chung** theo giờ nhận để xếp xe tải chạy tuyến.

Bản thử nghiệm nối mọi danh sách rồi xếp lại từ đầu, và khi hai bưu phẩm cùng giờ thì thứ tự thay đổi giữa các lần in, làm đối soát lệch. Đội kỹ thuật yêu cầu **trộn lần lượt** từng bưu cục vào kết quả bằng phép trộn tự viết (Session 17): cùng giờ thì bưu cục đứng trước trong danh sách đi trước, và in **tổng số phép so sánh**.

Bạn xây dựng module **"Viettel Post Manifest CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_offices()` có 3 bưu cục; mỗi bưu phẩm là `(giờ nhận, mã)`. Mã dạng `VP` và 4 chữ số, không phân biệt hoa thường, không trùng ở mọi bưu cục. Giờ `HH:MM` từ 06:00 đến 21:00 (`check_time` có sẵn).

**Chức năng 1 — Xem các bưu cục** (số bưu phẩm).

**Chức năng 2 — Nhận bưu phẩm** vào một bưu cục; giờ không được sớm hơn bưu phẩm cuối của bưu cục đó.

**Chức năng 3 — Xem bảng kê chung** và dòng `Tổng <n> bưu phẩm, <c> phép so sánh`.

**Chức năng 4 — Xem bưu phẩm trong khung giờ** (tính cả hai đầu; không có thì in `Không có bưu phẩm trong khung giờ này`).

**Chức năng 5 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `), kiểm tra theo đúng thứ tự: `Bưu cục phải từ 1 đến <k>`, `Mã bưu phẩm phải có dạng VP và 4 chữ số`, `Mã bưu phẩm đã có: <mã>`, `Giờ phải có dạng HH:MM từ 06:00 đến 21:00`, `Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (<giờ>)`; khung giờ ngược: `Giờ bắt đầu không được muộn hơn giờ kết thúc`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== VIETTEL POST - BẢNG KÊ BƯU PHẨM =====
1. Xem các bưu cục
2. Nhận bưu phẩm
3. Xem bảng kê chung
4. Xem bưu phẩm trong khung giờ
5. Thoát
Chọn chức năng (1-5): 1
1. Cầu Giấy: 3 bưu phẩm
2. Hà Đông: 2 bưu phẩm
3. Long Biên: 3 bưu phẩm

[menu chính]
Chọn chức năng (1-5): 2
Bưu cục số: 2
Mã bưu phẩm: vp1009
Giờ nhận (HH:MM): 09:30
Đã nhận VP1009 tại bưu cục Hà Đông

[menu chính]
Chọn chức năng (1-5): 2
Bưu cục số: 1
Mã bưu phẩm: VP1001
Giờ nhận (HH:MM): 12:00
Lỗi: Mã bưu phẩm đã có: VP1001

[menu chính]
Chọn chức năng (1-5): 2
Bưu cục số: 3
Mã bưu phẩm: VP1010
Giờ nhận (HH:MM): 11:00
Lỗi: Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (11:30)

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Cùng giờ ở nhiều bưu cục.** `VP1001` (Cầu Giấy) và `VP1002` (Hà Đông) cùng 07:10: `VP1001` trước.

**Bẫy 2 — Bưu cục rỗng và chỉ một bưu cục.** Không bưu cục hoặc mọi bưu cục rỗng: bảng kê rỗng, 0 phép so sánh. Một bưu cục: trả list mới, không phải chính list của bưu cục.

**Bẫy 3 — Không sửa dữ liệu.** In bảng kê xong, danh sách của từng bưu cục vẫn nguyên.

**Bẫy 4 — Thứ tự kiểm tra lỗi.** Bưu cục sai báo trước, kể cả khi mã và giờ cũng sai.

**Bẫy 5 — Trung tâm lớn.** 20 bưu cục, 40.000 bưu phẩm trộn trong 3 giây; không dùng `sort()`, `sorted()`.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Giải thuật `merge_all` từng bước và lưu đồ; chạy tay trên dữ liệu mẫu: kết quả và số phép so sánh sau từng bưu cục (0, 4, 11).
- Vì sao điều kiện `<=` trong `merge_two` và thứ tự trộn bảo đảm quy định cùng giờ.
- Với k bưu cục mỗi bưu cục m bưu phẩm: số phần tử được chép qua các lần trộn lần lượt (cỡ k²·m/2); gợi ý một cách trộn khác tốn ít hơn (chỉ mô tả).

**(2) Triển khai code**

- Viết các hàm trong `bang_ke.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session18_TH04`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-18-thuc-hanh-cli/bai-04 rồi chép các tệp vào kho: `bang_ke.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
