# PHÂN TÍCH & THIẾT KẾ — CELLPHONES PRE-ORDER CLI

## 1. Phân tích Input / Output và các trường hợp bẫy

| Chức năng | Input | Output (Trường hợp thường) | Xử lý trường hợp biên / Bẫy dữ liệu |
| :--- | :--- | :--- | :--- |
| **1. Xem danh sách — Toàn bộ** | Chọn `1` -> chọn `1` | Chuỗi `to_text()` (VD: `KH101 -> ... -> None`) và `Tổng: <n> khách` | **Danh sách rỗng:** In `None` và `Tổng: 0 khách`. |
| **1. Xem danh sách — 1 trang 3 khách** | Chọn `1` -> chọn `2` -> nhập vị trí `start` | In tối đa 3 dòng dạng `<pos>. <mã khách>` | **Bẫy 3 (Trang cuối):** Nếu `start = n - 1`, chỉ in 2 khách (`n-1` và `n`); nếu `start = n`, chỉ in 1 khách.<br>**Bẫy 4 (Vị trí sai):** `start < 1`, `start > n`, không phải số nguyên, hoặc danh sách rỗng -> báo lỗi đúng giới hạn `1` đến `n`, không dừng chương trình. |
| **1. Menu phụ sai** | Chọn `1` -> nhập khác `1`, `2` (VD: `x`) | `Lựa chọn không hợp lệ.` | **Bẫy 5:** Quay lại menu chính, không dừng chương trình. |
| **2. Khách đặt cọc** | Chọn `2` -> nhập mã khách | `Đã nhận cọc của KHxxx, vị trí <n>.` | **Bẫy 2 (Danh sách rỗng):** Node mới vừa là `head` vừa là `tail`, vị trí `1`.<br>**Bẫy 5 (Nhập sai):** Mã viết thường (`kh106`) -> chuẩn hóa thành `KH106`. Mã sai dạng hoặc đã tồn tại -> báo lỗi, không thêm vào danh sách. |
| **3. Chèn khách ưu tiên** | Chọn `3` -> nhập mã khách -> nhập vị trí `pos` | `Đã chèn KHxxx vào vị trí <pos>.` | **Bẫy 5 (Thứ tự kiểm tra):** Kiểm tra mã hợp lệ và chưa trùng **trước** khi kiểm tra vị trí.<br>**Bẫy 1 (Cuối):** Chèn vào `n + 1` phải cập nhật `tail`.<br>**Bẫy 2 (Đầu/Rỗng):** Chèn vào `1` phải cập nhật `head` (nếu rỗng thì cập nhật cả `tail`).<br>**Bẫy 4 (Vị trí sai):** Ngoài `1..n+1` hoặc không phải số nguyên -> báo lỗi theo giới hạn hiện tại `1` đến `n + 1`. |
| **4. Hủy suất theo vị trí** | Chọn `4` -> nhập vị trí `pos` | `Đã hủy suất của KHxxx tại vị trí <pos>.` | **Bẫy 5 (Danh sách rỗng):** Báo danh sách đang trống, không hỏi/không xóa.<br>**Bẫy 1 (Hủy cuối):** Hủy vị trí `n` phải lùi `tail` về node trước đó.<br>**Bẫy 2 (Hủy đầu / 1 node):** Hủy vị trí `1` cập nhật `head`; nếu chỉ có 1 node thì đưa cả `head` và `tail` về `None`.<br>**Bẫy 4 (Vị trí sai):** Ngoài `1..n` hoặc không phải số nguyên -> báo lỗi. |
| **5. Thoát** | Chọn `5` | In thông báo thoát và kết thúc vòng lặp | Không phát sinh lỗi. |
| **Menu chính sai** | Nhập ngoài `1`–`5` | `Lựa chọn không hợp lệ.` | **Bẫy 5:** In lại menu chính, không dừng chương trình. |

---

## 2. Luồng chương trình (Mã giả)

```text
KHỞI TẠO preorder_list = make_list()   // KH101 -> KH102 -> KH103 -> KH104 -> KH105 -> None

LẶP VÔ HẠN:
    IN menu chính (1..5)
    NHẬP choice = strip(input("Chọn chức năng (1-5): "))

    NẾU choice == "1":
        IN "1. Toàn bộ  2. Một trang 3 khách"
        NHẬP sub_choice = strip(input("Chọn cách xem: "))
        NẾU sub_choice == "1":
            IN preorder_list.to_text()
            IN "Tổng: " + preorder_list.count() + " khách"
        NGƯỢC LẠI NẾU sub_choice == "2":
            NẾU preorder_list rỗng:
                IN thông báo danh sách trống
            NGƯỢC LẠI:
                NHẬP start -> kiểm tra số nguyên trong [1..n]
                NẾU hợp lệ: duyệt tối đa 3 node từ start và in "<pos>. <value>"
        NGƯỢC LẠI:
            IN "Lựa chọn không hợp lệ."

    NẾU choice == "2":
        NHẬP mã khách -> chuẩn hóa & kiểm tra định dạng + kiểm tra trùng
        NẾU hợp lệ:
            thêm cuối danh sách -> IN "Đã nhận cọc của <mã>, vị trí <n>."

    NẾU choice == "3":
        NHẬP mã khách -> kiểm tra định dạng & trùng TRƯỚC
        NẾU mã hợp lệ:
            NHẬP vị trí -> kiểm tra số nguyên trong [1..n+1]
            NẾU vị trí hợp lệ:
                preorder_list.insert_at(pos, code)
                IN thông báo đã chèn

    NẾU choice == "4":
        NẾU preorder_list rỗng:
            IN thông báo danh sách trống
        NGƯỢC LẠI:
            NHẬP vị trí -> kiểm tra số nguyên trong [1..n]
            NẾU hợp lệ:
                removed = preorder_list.remove_at(pos)
                IN thông báo đã hủy suất

    NẾU choice == "5":
        IN thông báo thoát và DỪNG VÒNG LẶP

    NGƯỢC LẠI:
        IN "Lựa chọn không hợp lệ."