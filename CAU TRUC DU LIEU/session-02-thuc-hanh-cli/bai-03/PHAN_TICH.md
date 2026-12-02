# Phân tích và Thiết kế — Hệ thống Check-in Hành khách Vietjet Air (VJ123)

## 1. Phân tích Input / Output & Xử lý Edge Cases

### Chức năng 1: Xem danh sách hành khách (Menu phụ 1–3)
- **Input:** Danh sách `passengers` hiện tại (đã sắp xếp tăng dần theo mã đặt chỗ; mỗi phần tử là `[ma_dat_cho, ho_ten, hanh_ly_kg]`), lựa chọn cách xem (`1`, `2`, `3`) và số lượng `k` (nếu chọn `2` hoặc `3`).
- **Output:**
  - **Chọn `1` (Toàn bộ):** In lần lượt từng hành khách `<stt>. <ma_dat_cho> | <ho_ten> | <hanh_ly> kg` (đánh số từ 1), cuối cùng in dòng `Tổng: <n> hành khách`.
  - **Chọn `2` (k người đầu):** Lấy tối đa `k` hành khách đầu tiên (nếu `k > len(passengers)` thì lấy toàn bộ danh sách), in từ `<stt>` 1 đến hết phần lát cắt.
  - **Chọn `3` (k người cuối):** Lấy tối đa `k` hành khách cuối cùng (nếu `k > len(passengers)` thì lấy toàn bộ danh sách), đánh số thứ tự từ 1 cho phần hiển thị (hoặc theo đúng định dạng in của chương trình).
  - **Bẫy 4 (Nhập sai ở menu phụ & số k):**
    - Menu phụ nhập khác `1`, `2`, `3` -> In `Lựa chọn không hợp lệ.` và quay về menu chính.
    - Nhập `k` không phải số nguyên dương ($\le 0$, số thập phân, ký tự chữ, bỏ trống) -> In `Lỗi: Số hành khách phải là số nguyên dương` và quay về menu chính.

### Chức năng 2: Check-in hành khách
- **Input:** `passengers`, `ma_dat_cho` (str), `ho_ten` (str), `hanh_ly_kg` (int).
- **Xử lý chuẩn hóa & chèn:**
  - Chuẩn hóa `ma_dat_cho` bằng `.strip().upper()` và `ho_ten` bằng `.strip()`.
  - Tìm chỉ số chèn `idx` sao cho mọi phần tử đứng trước có mã đặt chỗ nhỏ hơn `ma_dat_cho` và mọi phần tử từ `idx` trở đi có mã lớn hơn `ma_dat_cho`.
  - Thực hiện chèn vào vị trí `idx` để duy trì thứ tự tăng dần.
- **Output:**
  - **Hợp lệ (bao gồm Bẫy 3 — chèn ở đầu vị trí `1/n` hoặc cuối vị trí `n/n`):** In `Đã check-in <ma_dat_cho> ở vị trí <i>/<n>.` (với `i` tính từ 1, `n` là tổng số hành khách sau khi chèn).
  - **Bẫy 1 — Mã đặt chỗ sai định dạng:** Không khớp mẫu đúng 2 chữ cái tiếng Anh (A–Z) theo sau bởi đúng 3 chữ số (0–9), ví dụ `A1234`, `AB12`, `12ABC`, rỗng -> Giữ nguyên danh sách, in `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số`.
  - **Bẫy 2 — Dữ liệu nghiệp vụ sai:** Mã đặt chỗ đã check-in trước đó, họ tên rỗng, hoặc hành lý ký gửi không phải số nguyên trong đoạn $[0, 40]$ -> Giữ nguyên danh sách, in `Lỗi: <đúng thông báo trong docstring của check_in>`.

### Chức năng 3: Tra cứu mã đặt chỗ (Menu phụ 1–2)
- **Input:** `passengers`, lựa chọn cách tìm (`1`: Tìm tuần tự, `2`: Tìm có dừng sớm), `ma_can_tim` (str, chuẩn hóa `.strip().upper()`).
- **Output:**
  - **Cách `1` (Tìm tuần tự):** Duyệt từ đầu đến cuối; gặp mã trùng thì dừng và in `Tìm tuần tự: <ma> | <ho_ten> | <hanh_ly> kg (so sánh <so_lan> mã).`; duyệt hết không thấy thì in `Tìm tuần tự: không có <ma> (so sánh <n> mã).`.
  - **Cách `2` (Tìm có dừng sớm):** Duyệt từ đầu; nếu gặp mã bằng `ma_can_tim` thì dừng và in `Tìm có dừng sớm: <ma> | <ho_ten> | <hanh_ly> kg (so sánh <so_lan> mã).`; nếu gặp mã lớn hơn `ma_can_tim` (theo thứ tự từ điển) hoặc hết danh sách thì dừng ngay và in `Tìm có dừng sớm: không có <ma> (so sánh <so_lan> mã).`.
  - **Bẫy 4:** Nhập lựa chọn menu phụ khác `1` hoặc `2` -> In `Lựa chọn không hợp lệ.`.

### Chức năng 4: Thống kê hành lý
- **Input:** Danh sách `passengers` hiện tại.
- **Xử lý:** Dùng hai biến tích lũy đơn (`total_kg = 0`, `overweight_count = 0`) duyệt trực tiếp qua `passengers` mà không tạo bất kỳ list phụ hay lát cắt nào (bộ nhớ phụ $O(1)$).
- **Output:** In tổng số kg hành lý ký gửi và số lượng hành khách có hành lý vượt quá $20\text{ kg}$ (`kg > 20`).

### Chức năng 5 & Điều hướng Menu chính
- **Input:** Lựa chọn từ bàn phím.
- **Output:**
  - `1`–`4`: Thực thi chức năng tương ứng rồi hiển thị lại menu chính.
  - `5`: In `Đóng quầy check-in. Chúc chuyến bay tốt đẹp!` và thoát vòng lặp.
  - **Bẫy 4:** Nhập ngoài `1`–`5` hoặc bỏ trống -> In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và yêu cầu nhập lại.

---

## 2. Luồng chương trình (Mã giả)

```text
KHỞI TẠO passengers = make_passengers()

LẶP VÔ HẠN:
    HIỂN THỊ menu chính (1 đến 5)
    NHẬP choice từ bàn phím (strip)

    NẾU choice == "1":
        In "1. Toàn bộ  2. k người đầu  3. k người cuối"
        NHẬP sub_choice (strip)
        NẾU sub_choice == "1":
            In toàn bộ passengers và dòng "Tổng: <len(passengers)> hành khách"
        NGƯỢC LẠI NẾU sub_choice trong ("2", "3"):
            NHẬP raw_k
            THỬ chuyển raw_k sang số nguyên dương k:
                Lấy lát cắt k người đầu (nếu "2") hoặc k người cuối (nếu "3")
                In danh sách đã chọn đánh số từ 1
            BẮT LỖI ValueError (e):
                In "Lỗi: " + str(e)
        NGƯỢC LẠI:
            In "Lựa chọn không hợp lệ."

    NGƯỢC LẠI NẾU choice == "2":
        NHẬP ma_dat_cho, ho_ten, raw_kg
        THỬ:
            Kiểm tra raw_kg là chuỗi số nguyên hợp lệ, ép sang int
            Gọi check_in(passengers, ma_dat_cho, ho_ten, hanh_ly_kg) -> pos (1-based)
            In "Đã check-in <ma_dat_cho> ở vị trí <pos>/<len(passengers)>."
        BẮT LỖI ValueError (e):
            In "Lỗi: " + str(e)

    NGƯỢC LẠI NẾU choice == "3":
        In "1. Tìm tuần tự  2. Tìm có dừng sớm"
        NHẬP sub_choice (strip)
        NẾU sub_choice == "1":
            NHẬP ma_can_tim
            Gọi linear_search(passengers, ma_can_tim) -> (khach, so_lan)
            In kết quả tìm tuần tự kèm số lần so sánh
        NGƯỢC LẠI NẾU sub_choice == "2":
            NHẬP ma_can_tim
            Gọi early_stop_search(passengers, ma_can_tim) -> (khach, so_lan)
            In kết quả tìm có dừng sớm kèm số lần so sánh
        NGƯỢC LẠI:
            In "Lựa chọn không hợp lệ."

    NGƯỢC LẠI NẾU choice == "4":
        Gọi baggage_stats(passengers) -> (tong_kg, so_khach_vuot_20)
        In thống kê tổng kg và số khách vượt 20 kg

    NGƯỢC LẠI NẾU choice == "5":
        In "Đóng quầy check-in. Chúc chuyến bay tốt đẹp!"
        THOÁT VÒNG LẶP

    NGƯỢC LẠI:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."