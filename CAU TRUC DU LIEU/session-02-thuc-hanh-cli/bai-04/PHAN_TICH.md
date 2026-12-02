# Phân tích và Thiết kế — Hệ thống Bảng Doanh số Nhân viên TGDĐ Quận 7

## 1. Phân tích Input / Output & Xử lý Edge Cases

### Chức năng 1: Xem bảng doanh số (Menu phụ 1–2)
- **Input:** Danh sách `staff` hiện tại (mỗi phần tử là list con `[ma_nv, ho_ten, doanh_so_trieu]`), lựa chọn cách xem (`1` hoặc `2`).
- **Output:**
  - **Chọn `1` (Theo thứ tự trong bảng):** In từng nhân viên theo đúng thứ tự lưu trữ gốc: `<stt>. <ma_nv> | <ho_ten> | <doanh_so> triệu`.
  - **Chọn `2` (Xếp hạng doanh số):** Sắp xếp bản sao giảm dần theo doanh số; nếu doanh số bằng nhau thì giữ nguyên thứ tự xuất hiện trước trong bảng gốc (ví dụ `NV02` đứng trước `NV04` cùng đạt `95 triệu`). Bảng `staff` gốc giữ nguyên thứ tự.
  - **Bẫy 3 (Bảng rỗng):** Nếu `staff` không có phần tử nào -> In `Chưa có nhân viên nào.` và quay về menu chính.
  - **Bẫy 4 (Menu phụ sai):** Nhập khác `1` hoặc `2` -> In `Lựa chọn không hợp lệ.` và quay về menu chính.

### Chức năng 2: Cập nhật nhân viên (Menu phụ 1–2)
- **Input:** `staff`, lựa chọn thao tác (`1`: cộng doanh số đơn mới; `2`: xóa nhân viên nghỉ việc), `ma_nv` (chuẩn hóa `.strip().upper()`), và `doanh_so_them` (nếu chọn `1`).
- **Output:**
  - **Chọn `1` (Cộng doanh số):**
    - Hợp lệ: Cộng `doanh_so_them` (số nguyên dương $> 0$) vào doanh số tháng của nhân viên có mã tương ứng, in thông báo xác nhận doanh số mới.
    - Bẫy 2: Mã nhân viên không tồn tại -> Giữ nguyên bảng, in `Lỗi: Không có nhân viên <MÃ>`. Số tiền nhập $\le 0$, số thực, chữ hoặc bỏ trống -> Giữ nguyên bảng, in `Lỗi: <đúng thông báo trong docstring của doanh_so.py>`.
  - **Chọn `2` (Xóa nhân viên):**
    - Hợp lệ: Xóa phần tử nhân viên khỏi danh sách `staff` và in thông báo xác nhận.
    - Bẫy 2: Mã nhân viên không tồn tại -> Giữ nguyên bảng, in `Lỗi: Không có nhân viên <MÃ>`.
  - **Bẫy 4 (Menu phụ sai):** Nhập khác `1` hoặc `2` -> In `Lựa chọn không hợp lệ.`.

### Chức năng 3: Cao nhất và thấp nhất
- **Input:** Danh sách `staff` hiện tại.
- **Xử lý:** Duyệt qua danh sách đúng **một vòng lặp duy nhất** từ đầu đến cuối; chỉ cập nhật khi gặp phần tử có doanh số thực sự lớn hơn (`>`) mức cao nhất hiện tại hoặc thực sự nhỏ hơn (`<`) mức thấp nhất hiện tại (nhờ dùng so sánh ngặt nên nếu doanh số bằng nhau sẽ tự động giữ người đứng trước). Không dùng `sort()`, `sorted()`, `max()`, `min()`.
- **Output:**
  - **Bảng có dữ liệu:** In hai dòng:
    `Cao nhất: <ma_nv> | <ho_ten> | <doanh_so> triệu`
    `Thấp nhất: <ma_nv> | <ho_ten> | <doanh_so> triệu`
  - **Bẫy 3 (Bảng rỗng):** In `Chưa có nhân viên nào.`.

### Chức năng 4: Thống kê (Menu phụ 1–2)
- **Input:** Danh sách `staff`, lựa chọn thống kê (`1`: số nhân viên đạt KPI; `2`: doanh số trung bình), và `nguong_kpi` (nếu chọn `1`).
- **Output:**
  - **Bẫy 3 (Bảng rỗng):** Kiểm tra bảng rỗng trước tiên; nếu rỗng in `Chưa có nhân viên nào.` (tránh lỗi chia cho 0 ở thống kê trung bình).
  - **Chọn `1` (Số nhân viên đạt KPI):**
    - Hợp lệ (`nguong_kpi` là số nguyên dương $> 0$): Đếm số nhân viên có `doanh_so >= nguong_kpi` và in `Đạt KPI <nguong_kpi> triệu: <k>/<n> nhân viên.`.
    - Bẫy 2: `nguong_kpi` không phải số nguyên dương -> In `Lỗi: <đúng thông báo trong docstring>`.
  - **Chọn `2` (Doanh số trung bình):** Tính `tong_doanh_so / len(staff)`, làm tròn 1 chữ số thập phân và đổi dấu chấm thập phân thành dấu phẩy (ví dụ `104,0 triệu`).
  - **Bẫy 4 (Menu phụ sai):** Nhập khác `1` hoặc `2` -> In `Lựa chọn không hợp lệ.`.

### Chức năng 5 & Điều hướng Menu chính
- **Input:** Lựa chọn từ bàn phím.
- **Output:**
  - `1`–`4`: Chạy chức năng tương ứng rồi hiển thị lại menu chính.
  - `5`: In `Đã chốt bảng doanh số. Tạm biệt!` và thoát vòng lặp.
  - **Bẫy 4:** Nhập ngoài `1`–`5` hoặc bỏ trống -> In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và yêu cầu nhập lại.

---

## 2. Luồng chương trình (Mã giả)

```text
KHỞI TẠO staff = make_staff()

LẶP VÔ HẠN:
    HIỂN THỊ menu chính (1 đến 5)
    NHẬP choice từ bàn phím (strip)

    NẾU choice == "1":
        NẾU staff rỗng:
            In "Chưa có nhân viên nào."
        NGƯỢC LẠI:
            In "1. Theo thứ tự trong bảng  2. Xếp hạng doanh số"
            NHẬP sub_choice (strip)
            NẾU sub_choice == "1":
                In từng nhân viên trong staff theo thứ tự gốc
            NGƯỢC LẠI NẾU sub_choice == "2":
                Gọi rank_staff(staff) -> ranked_list
                In từng nhân viên trong ranked_list
            NGƯỢC LẠI:
                In "Lựa chọn không hợp lệ."

    NGƯỢC LẠI NẾU choice == "2":
        In "1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc"
        NHẬP sub_choice (strip)
        NẾU sub_choice == "1":
            NHẬP ma_nv, raw_amount
            THỬ:
                Kiểm tra raw_amount là số nguyên dương
                Gọi add_sales(staff, ma_nv, amount)
                In thông báo cập nhật doanh số mới
            BẮT LỖI ValueError (e):
                In "Lỗi: " + str(e)
        NGƯỢC LẠI NẾU sub_choice == "2":
            NHẬP ma_nv
            THỬ:
                Gọi remove_staff(staff, ma_nv)
                In thông báo đã xóa nhân viên
            BẮT LỖI ValueError (e):
                In "Lỗi: " + str(e)
        NGƯỢC LẠI:
            In "Lựa chọn không hợp lệ."

    NGƯỢC LẠI NẾU choice == "3":
        NẾU staff rỗng:
            In "Chưa có nhân viên nào."
        NGƯỢC LẠI:
            Gọi best_and_worst(staff) -> (best, worst)
            In "Cao nhất: <best[0]> | <best[1]> | <best[2]> triệu"
            In "Thấp nhất: <worst[0]> | <worst[1]> | <worst[2]> triệu"

    NGƯỢC LẠI NẾU choice == "4":
        NẾU staff rỗng:
            In "Chưa có nhân viên nào."
        NGƯỢC LẠI:
            In "1. Số nhân viên đạt KPI  2. Doanh số trung bình"
            NHẬP sub_choice (strip)
            NẾU sub_choice == "1":
                NHẬP raw_kpi
                THỬ:
                    Kiểm tra raw_kpi là số nguyên dương
                    Gọi count_kpi(staff, kpi) -> passed_count
                    In "Đạt KPI <kpi> triệu: <passed_count>/<len(staff)> nhân viên."
                BẮT LỖI ValueError (e):
                    In "Lỗi: " + str(e)
            NGƯỢC LẠI NẾU sub_choice == "2":
                Gọi average_sales(staff) -> avg_val
                Định dạng avg_val 1 chữ số thập phân với dấu phẩy và in ra
            NGƯỢC LẠI:
                In "Lựa chọn không hợp lệ."

    NGƯỢC LẠI NẾU choice == "5":
        In "Đã chốt bảng doanh số. Tạm biệt!"
        THOÁT VÒNG LẶP

    NGƯỢC LẠI:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."