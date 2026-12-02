# Phân tích và Thiết kế — Hệ thống Quản lý Kho sách Fahasa

## 1. Phân tích Input / Output & Xử lý Edge Cases

### Chức năng 1: Xem kho sách
- **Input:** Danh sách `books` hiện tại (mỗi phần tử có dạng `[ma_sach, ten_sach, so_ton, gia_ban]`).
- **Output:**
  - In danh sách từng đầu sách kèm số thứ tự từ 1: `<stt>. <ma_sach> | <ten_sach> | tồn <so_ton> | <gia_ban>đ` (giá bán phân tách hàng nghìn bằng dấu chấm `.`).
  - Cuối cùng in dòng tổng hợp: `Tổng: <a> đầu sách, <b> cuốn, trị giá <c>` (trong đó `<c>` là tổng $\sum (\text{so\_ton} \times \text{gia\_ban})$, định dạng có `đ`). Nếu kho rỗng, in `Tổng: 0 đầu sách, 0 cuốn, trị giá 0đ`.

### Chức năng 2: Nhập sách
- **Input:** `books`, `ma_sach` (str). Chuẩn hóa `ma_sach` bằng `.strip().upper()`.
- **Luồng 1 — Mã sách đã tồn tại trong kho:**
  - Hiển thị thông tin sách hiện có: `Mã đã có: <ten_sach> (tồn <so_ton>).`
  - Yêu cầu nhập `so_luong_nhap` (số nguyên dương $> 0$).
  - **Hợp lệ:** Cộng dồn vào tồn kho hiện tại và in `Đã cộng thêm sách. Tồn mới: <ton_moi>.`
  - **Bẫy 1 (Số lượng sai):** Nhập `0`, số âm `-2`, số thập phân `2.5`, chữ `abc` hoặc để trống -> Giữ nguyên kho, in `Lỗi: Số lượng phải là số nguyên dương`.
- **Luồng 2 — Mã sách mới chưa có trong kho:**
  - Nếu mã sách rỗng (sau `strip()`): Ném lỗi theo docstring và in `Lỗi: <thông báo>`.
  - Hỏi lần lượt `ten_sach`, `gia_ban` (số nguyên dương $> 0$), `so_luong_nhap` (số nguyên dương $> 0$).
  - **Hợp lệ:** Thêm `[ma_sach, ten_sach, so_luong_nhap, gia_ban]` vào cuối danh sách `books` và in `Đã thêm sách mới <ma_sach>. Kho có <n> đầu sách.`
  - **Bẫy 1 & Bẫy 3:**
    - Tên sách rỗng -> Giữ nguyên kho, in `Lỗi: <thông báo tên trống trong docstring>`.
    - Giá bán $\le 0$, số thực, chữ hoặc bỏ trống -> Giữ nguyên kho, in `Lỗi: Giá bán phải là số nguyên dương`.
    - Số lượng nhập $\le 0$, số thực, chữ hoặc bỏ trống -> Giữ nguyên kho, in `Lỗi: Số lượng phải là số nguyên dương`.

### Chức năng 3: Bán sách
- **Input:** `books`, `ma_sach` (str), `so_luong_ban` (int).
- **Output:**
  - **Hợp lệ:** Trừ tồn kho (`so_ton -= so_luong_ban`), cho phép tồn giảm về `0` nếu bán hết. In số cuốn còn lại (ví dụ: `Đã bán <so_luong_ban> cuốn <ten_sach>. Còn lại: <ton_moi>.`).
  - **Bẫy 2 (Bán sai) & Bẫy 1:**
    - Mã sách không tồn tại trong kho -> In `Lỗi: Mã sách <MÃ> không có trong kho` (`<MÃ>` viết hoa).
    - Số lượng bán không phải số nguyên dương -> In `Lỗi: Số lượng phải là số nguyên dương`.
    - Số lượng bán lớn hơn số cuốn tồn hiện tại -> Giữ nguyên tồn kho, in `Lỗi: Không đủ sách: còn <n> cuốn`.

### Chức năng 4: Top 3 sách tồn nhiều nhất
- **Input:** Danh sách `books` hiện tại.
- **Output:**
  - In tiêu đề `Top 3 sách tồn nhiều nhất:` và tối đa 3 đầu sách có số tồn cao nhất theo định dạng `<stt>. <ma_sach> | <ten_sach> | tồn <so_ton> | <gia_ban>đ`.
  - Nếu các đầu sách có số tồn bằng nhau, giữ nguyên thứ tự xuất hiện trước trong kho (tính ổn định — *stable sort*).
  - **Ràng buộc:** Danh sách `books` gốc giữ nguyên thứ tự ban đầu sau khi xem top.

### Chức năng 5 & Điều hướng Menu
- **Input:** Lựa chọn từ bàn phím (chuỗi ký tự).
- **Output:**
  - `1`–`4`: Chạy chức năng tương ứng rồi hiển thị lại menu.
  - `5`: In `Đã đóng sổ kho. Hẹn gặp lại!` và thoát chương trình.
  - **Bẫy 4:** Nhập ký tự/số ngoài `1`–`5` hoặc bỏ trống -> In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và yêu cầu nhập lại.

---

## 2. Luồng chương trình (Mã giả)

```text
KHỞI TẠO books = make_books()

LẶP VÔ HẠN:
    HIỂN THỊ menu (1 đến 5)
    NHẬP choice từ người dùng (bỏ khoảng trắng hai đầu)

    NẾU choice == "1":
        Tính tổng số đầu sách, tổng số cuốn, tổng trị giá kho
        In danh sách từng đầu sách kèm số thứ tự
        In dòng tổng kết kho
    NGƯỢC LẠI NẾU choice == "2":
        Nhập ma_sach -> chuẩn hóa in hoa
        Tìm sách theo ma_sach trong books
        NẾU sách đã tồn tại:
            In "Mã đã có: <ten_sach> (tồn <so_ton>)."
            Nhập so_luong_nhap
            THỬ kiểm tra số nguyên dương và gọi restock_book(...)
                In "Đã cộng thêm sách. Tồn mới: <ton_moi>."
            BẮT LỖI ValueError (e):
                In "Lỗi: " + str(e)
        NGƯỢC LẠI (mã sách mới):
            THỬ:
                Kiểm tra ma_sach không rỗng
                Nhập ten_sach, gia_ban, so_luong_nhap
                Kiểm tra gia_ban, so_luong_nhap là số nguyên dương
                Gọi add_book(books, ma_sach, ten_sach, so_luong_nhap, gia_ban)
                In "Đã thêm sách mới <ma_sach>. Kho có <len(books)> đầu sách."
            BẮT LỖI ValueError (e):
                In "Lỗi: " + str(e)
    NGƯỢC LẠI NẾU choice == "3":
        Nhập ma_sach, so_luong_ban
        THỬ:
            Kiểm tra so_luong_ban là số nguyên dương
            Gọi sell_book(books, ma_sach, so_luong_ban)
            In thông báo bán thành công và số tồn còn lại
        BẮT LỖI ValueError (e):
            In "Lỗi: " + str(e)
    NGƯỢC LẠI NẾU choice == "4":
        Gọi top_stock_books(books, limit=3)
        In tiêu đề và danh sách tối đa 3 đầu sách trả về
    NGƯỢC LẠI NẾU choice == "5":
        In "Đã đóng sổ kho. Hẹn gặp lại!"
        THOÁT VÒNG LẶP
    NGƯỢC LẠI:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."