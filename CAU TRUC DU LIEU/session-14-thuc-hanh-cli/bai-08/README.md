# Hệ thống sổ tồn kho theo mã SKU của Coolmate

### 1. Bối cảnh & Vấn đề

![Nhân viên kho Coolmate nhập, xuất và tra tồn theo mã SKU](minh_hoa.png)

*Nhân viên kho Coolmate nhập, xuất và tra tồn theo mã SKU*

Kho **Coolmate** quản lý hàng theo **mã SKU** (ví dụ `AT-BASIC-M`: áo thun basic cỡ M). Nhân viên nhập kho, xuất kho cho đơn hàng và tra tồn hàng nghìn lần mỗi ngày; số mã tăng nhanh mỗi mùa (màu, cỡ, mẫu mới).

Bản đầu lưu tồn kho bằng list các cặp `[sku, số lượng]`: đúng nhưng mỗi thao tác duyệt cả list. Đội kỹ thuật muốn **hai giải pháp cùng giao diện** `StockV1`, `StockV2` để so sánh; giải pháp 2 là **bảng băm chaining tự cài** đúng như Session 13–14 (không dùng `dict`, `set` của Python), giữ hệ số tải không quá 0,75 bằng cách gấp đôi số ô.

Bạn xây dựng module **"Coolmate Stock Ledger CLI"**.

### 2. Yêu cầu nghiệp vụ

Kho mẫu `make_store()` có 6 mã; `Store`, `make_store`, `workload` có sẵn. Dòng hàng dạng `SKU xSỐ`: SKU 3 đến 15 ký tự chữ, số, gạch ngang (không phân biệt hoa thường), số lượng 1 đến 10.000.

**Chức năng 1 — Tra tồn.**

**Chức năng 2 — Nhập kho** (mã mới thì tạo).

**Chức năng 3 — Xuất kho.**

**Chức năng 4 — Chọn giải pháp** (menu phụ), giữ nguyên mã và tồn.

**Chức năng 5 — Đo** với n = 2.000, 4.000, 8.000.

**Chức năng 6 — Thoát.**

Giao diện: `add(sku, qty)`, `take(sku, qty)`, `qty(sku)`, `size()`, `pairs()` (thông báo lỗi trong docstring `StockV1`); dòng hàng sai báo `Dòng hàng sai dạng: <dòng>`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== COOLMATE - TỒN KHO =====
1. Tra tồn theo mã
2. Nhập kho
3. Xuất kho
4. Chọn giải pháp sổ tồn
5. Đo so sánh hai giải pháp
6. Thoát
Chọn chức năng (1-6): 1
Mã SKU: at-basic-m
AT-BASIC-M: tồn 120

[menu chính]
Chọn chức năng (1-6): 1
Mã SKU: AT-BASIC-S
Lỗi: Không có mã AT-BASIC-S

[menu chính]
Chọn chức năng (1-6): 2
Hàng nhập: at-basic-s x30
Đã nhập 30 AT-BASIC-S. Tồn: 30

[menu chính]
Chọn chức năng (1-6): 2
Hàng nhập: AT x5
Lỗi: Dòng hàng sai dạng: AT x5

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 5 in dạng sau (máy soạn đề, Python 3.13):

```plaintext
n | giải pháp 1 (ms) | giải pháp 2 (ms)
2000 | 194.3 | 9.5
4000 | 808.0 | 20.9
8000 | 3184.3 | 43.2
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Tồn bằng 0.** Mã có tồn 0 vẫn tra được; xuất thêm báo không đủ hàng.

**Bẫy 2 — Mã chưa từng nhập.** Tra, xuất báo không có mã; nhập thì tạo mã mới.

**Bẫy 3 — Đổi giải pháp giữa chừng.** Mọi mã và tồn giữ nguyên.

**Bẫy 4 — Bảng băm lớn dần.** Giải pháp 2 với 100.000 mã trong 3 giây, hệ số tải không quá 0,75.

**Bẫy 5 — Nhập sai.** SKU quá ngắn, có dấu cách hay gạch dưới, thiếu `x`, số lượng 0 hoặc trên 10.000; menu phụ và menu chính sai.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Đề xuất hai giải pháp (ý tưởng, hình dữ liệu sau khi tạo kho mẫu: list các cặp, và các ô của bảng băm 8 ô; mã giả); số cặp bị duyệt mỗi thao tác.
- Bảng so sánh 5 tiêu chí kèm số đo chức năng 5 trên máy bạn; chọn giải pháp và giải thích. Nếu được dùng `dict` thì bạn chọn gì, vì sao?

**(2) Triển khai code**

- Viết các hàm trong `ton_kho.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 5 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session14_TH08`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-14-thuc-hanh-cli/bai-08 rồi chép các tệp vào kho: `ton_kho.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
