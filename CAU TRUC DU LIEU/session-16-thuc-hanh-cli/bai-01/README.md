# Hệ thống bảng giá rau củ trong ngày của Bách Hóa Xanh

### 1. Bối cảnh & Vấn đề

![Nhân viên Bách Hóa Xanh cập nhật bảng giá rau củ đầu ngày](minh_hoa.png)

*Nhân viên Bách Hóa Xanh cập nhật bảng giá rau củ đầu ngày*

Mỗi sáng, cửa hàng **Bách Hóa Xanh** nhập giá rau củ trong ngày theo thứ tự hàng về. Màn hình ở quầy rau phải hiện bảng giá **từ thấp đến cao** để khách dễ chọn, và dải "k món rẻ nhất" cho chương trình khuyến mãi. Giá đổi nhiều lần trong ngày; mỗi lần đổi, bảng phải được xếp lại.

Bản thử nghiệm gọi `sort()` thẳng lên list gốc nên thứ tự nhập hàng bị mất (bộ phận kho cần thứ tự này), và hai món cùng giá đổi chỗ cho nhau giữa các lần xem. Đội kỹ thuật yêu cầu **tự viết Selection sort** (Session 15) trên **bản chép**: cùng giá thì xếp theo tên.

Bạn xây dựng module **"Bách Hóa Xanh Price Board CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_items()` có 5 mặt hàng, mỗi mặt hàng là `[tên, giá]`. Tên không phân biệt hoa thường, bỏ khoảng trắng hai đầu. Giá hợp lệ: số nguyên từ 1.000 đến 500.000 (đồng/kg).

**Chức năng 1 — Xem bảng giá** tăng dần.

**Chức năng 2 — Thêm mặt hàng.**

**Chức năng 3 — Đổi giá.**

**Chức năng 4 — Xem k món rẻ nhất** (k từ 1 đến số mặt hàng).

**Chức năng 5 — Thoát** (in số mặt hàng).

Thông báo lỗi (in sau `Lỗi: `): `Giá phải là số nguyên từ 1000 đến 500000`, `Tên mặt hàng không được để trống`, `Mặt hàng đã có: <tên>`, `Không có mặt hàng <tên>`, `Số mặt hàng phải từ 1 đến <n>`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== BÁCH HÓA XANH - BẢNG GIÁ RAU CỦ =====
1. Xem bảng giá (thấp đến cao)
2. Thêm mặt hàng
3. Đổi giá
4. Xem k món rẻ nhất
5. Thoát
Chọn chức năng (1-5): 1
1. Hành lá - 8000 đ/kg
2. Cải ngọt - 18000 đ/kg
3. Cà rốt - 22000 đ/kg
4. Cà chua - 25000 đ/kg
5. Khoai tây - 32000 đ/kg

[menu chính]
Chọn chức năng (1-5): 2
Tên mặt hàng:  Bí đỏ
Giá (đồng/kg): 15000
Đã thêm Bí đỏ

[menu chính]
Chọn chức năng (1-5): 2
Tên mặt hàng: hành lá
Giá (đồng/kg): 9000
Lỗi: Mặt hàng đã có: hành lá

[menu chính]
Chọn chức năng (1-5): 2
Tên mặt hàng: Mướp
Giá (đồng/kg): 800
Lỗi: Giá phải là số nguyên từ 1000 đến 500000

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Tên viết khác kiểu.** `hành lá` trùng `Hành lá`; `Cà chua` và `cà chua` là một mặt hàng khi đổi giá.

**Bẫy 2 — Giá sai.** Dưới 1.000, trên 500.000, số thập phân, số âm, chữ, chuỗi rỗng; lỗi không làm đổi bảng.

**Bẫy 3 — Cùng giá.** Ba món cùng 20.000 đồng phải hiện theo tên, lần xem nào cũng như nhau.

**Bẫy 4 — Không sửa bảng gốc.** Xem bảng giá xong, list gốc vẫn theo thứ tự nhập hàng.

**Bẫy 5 — Cửa hàng lớn.** Xếp 2.000 mặt hàng trong 3 giây; không dùng `sort()`, `sorted()`.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Giải thuật Selection sort từng bước trên bản chép (B1, B2, …) và lưu đồ; chạy tay trên 5 mặt hàng mẫu: list sau mỗi lượt.
- Số phép so sánh với n mặt hàng; vì sao Selection sort tốn như nhau dù bảng đã gần xếp xong.
- Vì sao phải chép từng cặp `[tên, giá]` chứ không chỉ chép list ngoài (gợi ý: đổi giá sau khi đã lấy bảng xếp).

**(2) Triển khai code**

- Viết các hàm trong `bang_gia.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session16_TH01`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-16-thuc-hanh-cli/bai-01 rồi chép các tệp vào kho: `bang_gia.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
