# Phân tích và Thiết kế — Hệ thống Quản lý Đơn giao GHTK

## 1. Phân tích Input / Output & Xử lý Edge Cases

### Chức năng 1: Xem danh sách đơn và tổng tiền thu hộ
- **Input:** Danh sách `orders` hiện tại (mỗi phần tử là list `[ma_don, nguoi_nhan, quan, tien_thu_ho]`).
- **Output:**
  - Nếu danh sách có đơn: In từng dòng theo định dạng `<stt>. <ma_don> | <nguoi_nhan> | <quan> | <tien_thu_ho>đ` (số tiền phân tách hàng nghìn bằng dấu chấm `.`). Cuối cùng in: `Tổng: <so_don> đơn, thu hộ <tong_tien>đ`.
  - Nếu danh sách rỗng (`0` đơn): Vẫn in dòng tổng: `Tổng: 0 đơn, thu hộ 0đ`.

### Chức năng 2: Thêm đơn mới
- **Input:** `orders`, `ma_don` (str), `nguoi_nhan` (str), `quan` (str), `tien_thu_ho` (int).
- **Xử lý chuẩn hóa:**
  - `ma_don`: xóa khoảng trắng hai đầu (`strip()`) và chuyển sang chữ in hoa (`upper()`).
  - `nguoi_nhan`, `quan`: xóa khoảng trắng hai đầu (`strip()`).
- **Output:**
  - **Trường hợp hợp lệ:** Thêm `[ma_don, nguoi_nhan, quan, tien_thu_ho]` vào cuối danh sách `orders`. In thông báo: `Đã thêm đơn <ma_don>. Hiện có <n> đơn.`
  - **Trường hợp bẫy (Edge Cases):** Hàm nghiệp vụ ném ngoại lệ `ValueError` với thông báo tương ứng, `main.py` bắt lỗi, giữ nguyên danh sách và in `Lỗi: <thông báo>`:
    - Mã đơn rỗng sau khi `strip()`.
    - Mã đơn đã tồn tại trong danh sách (so sánh không phân biệt hoa thường, ví dụ `gh1001` trùng với `GH1001`).
    - Tên người nhận rỗng sau khi `strip()`.
    - Tên quận rỗng sau khi `strip()`.
    - Tiền thu hộ không phải số nguyên không âm (ví dụ nhập chuỗi chữ `abc`, số thập phân `12.5`, số âm `-5000`, hoặc kiểu `bool`).

### Chức năng 3: Tra cứu đơn theo mã
- **Input:** `orders`, `ma_can_tim` (str).
- **Xử lý chuẩn hóa:** Chuẩn hóa `ma_can_tim` bằng `.strip().upper()`.
- **Output:**
  - **Tìm thấy:** Dừng vòng lặp ngay lập tức, trả về thông tin đơn và số lần đã so sánh mã. In: `Tìm thấy: <ma_don> | <nguoi_nhan> | <quan> | <tien_thu_ho>đ (đã so sánh <so_lan> mã).`
  - **Không tìm thấy (hoặc mã rỗng):** Duyệt hết danh sách, trả về `None` và số lần so sánh bằng tổng số đơn `n`. In: `Không tìm thấy đơn <ma_can_tim> (đã so sánh <n> mã).`

### Chức năng 4: Đếm đơn theo quận
- **Input:** `orders`, `ten_quan` (str).
- **Xử lý chuẩn hóa:** Chuẩn hóa chuỗi đầu vào và tên quận trong từng đơn bằng `.strip().lower()` để so sánh không phân biệt hoa thường.
- **Output:** Trả về số lượng đơn thuộc quận đó. In: `Quận <ten_quan> có <k> đơn.`

### Chức năng 5 & Điều hướng Menu
- **Input:** Lựa chọn từ bàn phím (chuỗi ký tự).
- **Output:**
  - Nhập `1`–`4`: Thực thi chức năng tương ứng, sau đó quay lại menu chính.
  - Nhập `5`: In `Đã lưu ca làm việc. Tạm biệt!` và kết thúc vòng lặp.
  - **Bẫy nhập liệu menu:** Nhập chữ (`abc`), số ngoài khoảng (`0`, `7`), số thực (`2.5`), hoặc bấm Enter trống -> In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và yêu cầu nhập lại, không làm dừng chương trình.

---

## 2. Luồng chương trình (Mã giả)

```text
KHỞI TẠO orders = make_orders()

LẶP VÔ HẠN:
    HIỂN THỊ menu chức năng (1 đến 5)
    NHẬP choice từ người dùng (bỏ khoảng trắng hai đầu)

    NẾU choice == "1":
        Tính tổng tiền thu hộ
        In từng đơn kèm số thứ tự và định dạng tiền
        In dòng tổng số đơn và tổng tiền
    NGƯỢC LẠI NẾU choice == "2":
        Nhập ma_don, nguoi_nhan, quan, chuoi_tien
        THỬ:
            Kiểm tra chuoi_tien là chuỗi số nguyên hợp lệ, ép kiểu sang int
            Gọi add_order(orders, ma_don, nguoi_nhan, quan, tien_thu_ho)
            In "Đã thêm đơn <ma_don>. Hiện có <len(orders)> đơn."
        BẮT LỖI ValueError (biến e):
            In "Lỗi: " + str(e)
    NGƯỢC LẠI NẾU choice == "3":
        Nhập ma_can_tim
        Gọi find_order(orders, ma_can_tim) -> (don, so_lan_so_sanh)
        NẾU don khác None:
            In thông tin đơn kèm "(đã so sánh <so_lan_so_sanh> mã)."
        NGƯỢC LẠI:
            In "Không tìm thấy đơn <ma_can_tim> (đã so sánh <so_lan_so_sanh> mã)."
    NGƯỢC LẠI NẾU choice == "4":
        Nhập ten_quan
        Gọi count_by_district(orders, ten_quan) -> so_don
        In "Quận <ten_quan> có <so_don> đơn."
    NGƯỢC LẠI NẾU choice == "5":
        In "Đã lưu ca làm việc. Tạm biệt!"
        THOÁT VÒNG LẶP
    NGƯỢC LẠI:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."