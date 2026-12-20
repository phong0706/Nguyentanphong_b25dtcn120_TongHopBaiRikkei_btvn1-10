# Hệ thống thứ tự lên máy bay của Vietjet Air

### 1. Bối cảnh & Vấn đề

![Nhân viên cửa ra máy bay Vietjet gọi khách theo nhóm và hàng ghế](minh_hoa.png)

*Nhân viên cửa ra máy bay Vietjet gọi khách theo nhóm và hàng ghế*

Ở cửa ra máy bay của **Vietjet Air**, nhân viên mời khách theo thứ tự: khách **Hỗ trợ đặc biệt** (người cao tuổi, gia đình có trẻ nhỏ) trước, rồi **SkyBoss**, rồi **Thường**. Trong cùng nhóm, khách ngồi **hàng cuối máy bay lên trước** để lối đi không bị tắc; cùng hàng thì theo chữ ghế A đến F. Khách check-in liên tục nên danh sách luôn được xếp lại; vì danh sách thường **gần như đã xếp**, nhóm chọn **Insertion sort** (Session 15) trên bản chép.

Bạn xây dựng module **"Vietjet Boarding CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_passengers()` có 6 khách `[mã vé, nhóm, ghế]`. Mã vé dạng `VJ` và 4 chữ số; nhóm không phân biệt hoa thường; ghế gồm hàng 1 đến 40 và chữ A đến F (`31F`), không phân biệt hoa thường.

**Chức năng 1 — Xem thứ tự lên máy bay** (`1. VJ1004 | Hỗ trợ đặc biệt | ghế 18B`; không còn ai thì `Không còn khách chờ`).

**Chức năng 2 — Check-in.**

**Chức năng 3 — Mời k khách** đầu danh sách lên máy bay (xóa khỏi danh sách chờ, in `Mời lên máy bay: <mã>, <mã>`).

**Chức năng 4 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `): `Mã vé phải có dạng VJ và 4 chữ số`, `Hành khách đã check-in: <mã>`, `Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường`, `Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F`, `Ghế <ghế> đã có người`, `Số khách phải từ 1 đến <n>`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====
1. Xem thứ tự lên máy bay
2. Check-in hành khách
3. Mời khách lên máy bay
4. Thoát
Chọn chức năng (1-4): 1
1. VJ1004 | Hỗ trợ đặc biệt | ghế 18B
2. VJ1002 | SkyBoss | ghế 2A
3. VJ1006 | SkyBoss | ghế 1C
4. VJ1005 | Thường | ghế 31A
5. VJ1003 | Thường | ghế 31F
6. VJ1001 | Thường | ghế 12C

[menu chính]
Chọn chức năng (1-4): 2
Mã vé: vj1007
Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): thường
Ghế: 25d
Đã check-in VJ1007

[menu chính]
Chọn chức năng (1-4): 2
Mã vé: VJ1008
Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): Thường
Ghế: 31f
Lỗi: Ghế 31F đã có người

[menu chính]
Chọn chức năng (1-4): 2
Mã vé: VJ1009
Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): VIP
Ghế: 3A
Lỗi: Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Ba khóa xếp.** Nhóm trước; trong nhóm hàng **lớn** trước; cùng hàng chữ ghế nhỏ trước (`31A` trước `31F`).

**Bẫy 2 — Viết khác kiểu.** `vj1007`, `thường`, `25d` là hợp lệ và được lưu dạng chuẩn.

**Bẫy 3 — Trùng.** Mã vé đã check-in; ghế đã có người (kể cả viết thường).

**Bẫy 4 — Mời quá số khách.** k = 0, k lớn hơn số khách chờ, chữ; mời hết thì danh sách trống.

**Bẫy 5 — Không sửa danh sách check-in** khi chỉ xem thứ tự; không dùng `sort()`, `sorted()`.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Thiết kế khóa so sánh hai khách theo ba tiêu chí (hàng giảm dần trong khi các tiêu chí khác tăng dần: làm thế nào?).
- Giải thuật Insertion sort từng bước, lưu đồ; chạy tay trên 6 khách mẫu.

**(2) Triển khai code**

- Viết các hàm trong `len_may_bay.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session16_TH04`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-16-thuc-hanh-cli/bai-04 rồi chép các tệp vào kho: `len_may_bay.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
