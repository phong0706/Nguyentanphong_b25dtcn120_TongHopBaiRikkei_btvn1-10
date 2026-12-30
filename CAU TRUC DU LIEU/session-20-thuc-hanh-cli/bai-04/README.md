# Hệ thống tính cước taxi theo bậc quãng đường của Vinasun

### 1. Bối cảnh & Vấn đề

![Tài xế Vinasun xem cước chuyến đi trên đồng hồ tính tiền](minh_hoa.png)

*Tài xế Vinasun xem cước chuyến đi trên đồng hồ tính tiền*

Taxi **Vinasun** tính cước **lũy tiến theo bậc quãng đường**: km đầu tiên một đơn giá, từ trên 1 km đến 10 km một đơn giá, từ trên 10 km đến 30 km một đơn giá, trên 30 km một đơn giá. Chuyến 12,5 km trả 1 km theo bậc 1, 9 km theo bậc 2 và 2,5 km theo bậc 3.

Phần mềm cũ tra bậc bằng chuỗi `if … elif` với dấu `<`, nên chuyến **đúng 10 km** bị tính sang bậc 3; mỗi lần đổi bảng cước phải sửa cả chuỗi điều kiện. Đội kỹ thuật yêu cầu tra bậc bằng **`bisect`** trên list ngưỡng (Session 19), ngưỡng thuộc **bậc dưới** ("đến 10 km" gồm 10 km), và chọn được loại xe ở **menu phụ**.

Bạn xây dựng module **"Vinasun Fare CLI"**.

### 2. Yêu cầu nghiệp vụ

Quãng đường lưu theo đơn vị 0,1 km (12.5 km là `125`) để tránh sai số số thực. `LIMITS = [10, 100, 300]` là ngưỡng bậc; `RATES` là đơn giá mỗi bậc của xe 4 chỗ và 7 chỗ (đồng/km). Cước mỗi bậc là phần quãng đường trong bậc nhân đơn giá, chia 10.

- **Chức năng 1 — Xem bảng cước** của loại xe đang chọn.

- **Chức năng 2 — Chọn loại xe** (menu phụ `4` hoặc `7`), in `Đang tính cho xe <4/7> chỗ`. Chương trình bắt đầu với xe 4 chỗ.

- **Chức năng 3 — Tính cước một chuyến**: in `<km> | bậc <b> | <cước>`.

- **Chức năng 4 — Tính cước nhiều chuyến**: nhập `12.5; 0.8; 31`, in từng chuyến và `Tổng <n> chuyến: <cước>`; một chuyến sai thì không in gì ngoài lỗi.

- **Chức năng 5 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `): `Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân`, `Loại xe phải là 4 hoặc 7`, `Chuyến thứ <k>: <lỗi>`, `Chưa nhập chuyến nào`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== VINASUN - TÍNH CƯỚC (XE 4 CHỖ) =====
1. Xem bảng cước
2. Chọn loại xe
3. Tính cước một chuyến
4. Tính cước nhiều chuyến
5. Thoát
Chọn chức năng (1-5): 1
Bậc 1 (đến 1.0 km): 12.000đ/km
Bậc 2 (đến 10.0 km): 15.800đ/km
Bậc 3 (đến 30.0 km): 13.600đ/km
Bậc 4 (trên 30.0 km): 11.000đ/km

[menu chính]
Chọn chức năng (1-5): 3
Quãng đường (km): 12.5
12.5 km | bậc 3 | 188.200đ

[menu chính]
Chọn chức năng (1-5): 3
Quãng đường (km): 10
10.0 km | bậc 2 | 154.200đ

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Đúng ngưỡng.** 1 km, 10 km, 30 km thuộc bậc dưới; 10.1 km mới sang bậc 3 (154.200đ và 155.560đ với xe 4 chỗ).

**Bẫy 2 — Quãng đường sai.** `0`, `1000`, `12.55`, `1,5`, `5.`, chữ: báo lỗi, không tính.

**Bẫy 3 — Cước lũy tiến.** Mỗi bậc chỉ tính phần quãng đường nằm trong bậc, không nhân cả chuyến với đơn giá của bậc cuối.

**Bẫy 4 — Một chuyến sai trong danh sách.** Báo đúng thứ tự chuyến sai, không in tổng.

**Bẫy 5 — Đối soát cuối ngày.** 100.000 chuyến trong 2 giây; `tier_of` không dùng `if`, `for`, `while`.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Chọn `bisect_left` hay `bisect_right` cho quy tắc "đến" kèm bảng bậc của 1, 1.1, 10, 10.1, 30, 30.1 km với cả hai hàm.
- Giải thuật tính cước lũy tiến từng bước và chạy tay chuyến 12.5 km (188.200đ); vì sao lưu theo 0,1 km thay vì số thực.
- Khi thêm một bậc mới vào bảng cước, phải sửa những gì (so với chuỗi `if … elif`); Big-O tra bậc.

**(2) Triển khai code**

- Viết các hàm trong `cuoc_taxi.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session20_TH04`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-20-thuc-hanh-cli/bai-04 rồi chép các tệp vào kho: `cuoc_taxi.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
