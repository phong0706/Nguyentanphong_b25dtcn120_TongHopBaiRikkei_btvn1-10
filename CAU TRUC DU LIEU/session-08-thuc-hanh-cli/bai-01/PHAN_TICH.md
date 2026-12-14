# PHÂN TÍCH & THIẾT KẾ — VIETTEL POST WAITING LINE CLI

## 1. Phân tích Input / Output và các trường hợp bẫy

| Chức năng | Input | Output (Trường hợp thường) | Xử lý trường hợp biên / Bẫy dữ liệu |
| :--- | :--- | :--- | :--- |
| **1. Xem hàng chờ** | Chọn `1` | Chuỗi `to_text()` (VD: `VP001 -> VP002 -> None`) và `Đang chờ: <n> khách` | **Hàng rỗng:** In `None` và `Đang chờ: 0 khách`. |
| **2. Lấy số** | Chọn `2` | `Đã cấp số VPxxx. Phía trước có <n-1> khách.` | **Sau khi gọi hết / có người bỏ về:** Bộ đếm `issued_count` chỉ tăng, không bao giờ cấp lại số cũ. Nếu hàng đang rỗng, `head` và `tail` cùng trỏ vào node mới, phía trước có `0` khách. |
| **3. Gọi khách tiếp theo** | Chọn `3` | `Mời khách số VPxxx đến quầy.` | **Bẫy 2 (Gọi người cuối cùng):** Cập nhật cả `head = None` và `tail = None`.<br>**Bẫy 3 (Hàng trống):** `remove_first()` ném `IndexError("danh sách rỗng, không có phần tử để lấy")`; `main.py` bắt lỗi và in `Không còn khách trong hàng chờ.` |
| **4. Tra vị trí** | Chọn `4`, nhập mã số | `VPxxx đang ở vị trí <pos>, còn <pos-1> khách phía trước.` | **Bẫy 4:** Nhập chữ thường (`vp003`) -> chuẩn hóa thành `VP003`. Nhập sai định dạng (không bắt đầu bằng `VP` + chữ số) -> báo sai định dạng. Không có trong hàng -> báo không tìm thấy. |
| **5. Khách bỏ về** | Chọn `5`, nhập mã số | `Khách VPxxx đã rời khỏi hàng chờ.` | **Bẫy 1 (Khách cuối bỏ về):** Xóa node `tail` phải cập nhật `tail = prev` và `prev.next = None` để khách lấy số sau không bị mất.<br>**Bẫy 4:** Chuẩn hóa chữ thường; báo lỗi nếu sai định dạng hoặc không tồn tại trong hàng. |
| **6. Thoát** | Chọn `6` | In thông báo kết thúc và dừng vòng lặp | Không có lỗi phát sinh. |
| **Menu sai** | Ký tự ngoài `1`–`6` | Báo lựa chọn không hợp lệ, yêu cầu nhập từ `1` đến `6` | **Bẫy 4:** Chương trình không dừng, in lại menu chính. |

---

## 2. Luồng chương trình (Mã giả)

```text
KHỞI TẠO line = make_line()  // Đã có VP001 -> VP002 -> VP003 -> VP004

LẶP VÔ HẠN:
    HIỂN THỊ menu chính (1..6)
    NHẬP choice = strip(input("Chọn chức năng (1-6): "))

    NẾU choice == "1":
        IN line.to_text()
        IN "Đang chờ: " + line.size + " khách"

    NẾU choice == "2":
        ticket = line.issue_ticket()
        IN "Đã cấp số " + ticket + ". Phía trước có " + (line.size - 1) + " khách."

    NẾU choice == "3":
        THỬ:
            ticket = line.remove_first()
            IN "Mời khách số " + ticket + " đến quầy."
        BẮT IndexError:
            IN "Không còn khách trong hàng chờ."

    NẾU choice == "4":
        NHẬP raw = input("Số thứ tự: ")
        ticket = chuẩn_hóa(raw)
        NẾU không hợp lệ(ticket):
            IN thông báo sai định dạng
        NGƯỢC LẠI:
            pos = line.find_position(ticket)
            NẾU pos == -1: IN không tìm thấy khách
            NGƯỢC LẠI: IN ticket + " đang ở vị trí " + pos + ", còn " + (pos - 1) + " khách phía trước."

    NẾU choice == "5":
        NHẬP raw = input("Số thứ tự: ")
        ticket = chuẩn_hóa(raw)
        NẾU không hợp lệ(ticket):
            IN thông báo sai định dạng
        NGƯỢC LẠI:
            NẾU line.remove(ticket) == True: IN khách đã rời khỏi hàng chờ
            NGƯỢC LẠI: IN không tìm thấy khách

    NẾU choice == "6":
        IN thông báo thoát
        DỪNG VÒNG LẶP

    NGƯỢC LẠI:
        IN thông báo lựa chọn không hợp lệ