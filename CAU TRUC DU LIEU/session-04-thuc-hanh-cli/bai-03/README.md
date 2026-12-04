# Phân tích và Thiết kế: J&T Waybill Check CLI

## 1. Input / Output & Xử lý ngoại lệ (Edge Cases)

* **Chức năng 1 — Kiểm tra mã vận đơn (Menu phụ):**
  * *Mục 1 (Kiểm tra một mã):*
    * *Input:* Chuỗi mã vận đơn nhập từ bàn phím (có thể chứa chữ thường, dấu cách, gạch ngang).
    * *Output (Thường):* Chuẩn hóa thành dạng `JT` + 10 chữ số. Nếu hợp lệ theo thuật toán Luhn, in `Mã <mã> hợp lệ.`; nếu sai chữ số cuối, in `Mã <mã> sai chữ số kiểm tra.`.
    * *Bẫy 1 (Mã gõ không chuẩn):* `jt 8402-1937-52` được làm sạch thành `JT8402193752` rồi kiểm tra.
    * *Bẫy 2 (Sai dạng):* Thiếu/thừa chữ số, không bắt đầu bằng `JT`, hoặc có ký tự lạ trong phần số -> In `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`.
  * *Mục 2 (Tính chữ số kiểm tra):*
    * *Input:* Chuỗi 9 chữ số đầu.
    * *Output (Thường):* Tính chữ số kiểm tra Luhn và in `Mã đầy đủ: JT<10 chữ số>`.
    * *Bẫy 2 (Sai dạng):* Không phải đúng 9 chữ số -> In thông báo lỗi định dạng tương ứng.
  * *Bẫy 5 (Menu phụ sai):* Nhập khác `1` hoặc `2` -> In `Lựa chọn không hợp lệ.`.

* **Chức năng 2 — Nhận đơn:**
  * *Input:* Chuỗi mã vận đơn và tên người nhận.
  * *Output (Thường):* Thêm thông tin đơn vào danh sách quản lý và in xác nhận nhận đơn thành công.
  * *Bẫy 2 & Bẫy 4:* Nếu mã sai định dạng, sai chữ số kiểm tra, mã đã tồn tại trong danh sách đã nhận (nhận trùng), hoặc tên người nhận rỗng -> Không thêm vào danh sách và in thông báo lỗi tương ứng từ `receive`.

* **Chức năng 3 — Kiểm tra lô mã của đối tác:**
  * *Input:* Chuỗi các mã cách nhau bởi dấu phẩy (ví dụ: `JT8402193752, jt 8402-1937-53`).
  * *Output (Thường):* In `Hợp lệ <a>/<n> mã.` và `Mã sai: <danh sách mã sai cách nhau bởi ', '>` (giữ nguyên thứ tự).
  * *Bẫy 3 (Lô rỗng / Không có mã sai):* Nếu lô rỗng, in `Hợp lệ 0/0 mã.`. Nếu tất cả đều hợp lệ (`a == n`), chỉ in `Hợp lệ <a>/<n> mã.` và không in dòng `Mã sai:`.

* **Chức năng 4 — Xem đơn đã nhận:**
  * *Input:* Danh sách các đơn đã nhận.
  * *Output:* Hiển thị danh sách từng đơn hàng theo số thứ tự. Nếu rỗng, in thông báo chưa có đơn nào.

* **Chức năng 5 & Menu chính:**
  * *Chọn 5:* Thoát chương trình.
  * *Bẫy 5 (Menu chính sai):* Nhập ngoài `1` đến `5` -> In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

---

## 2. Phân tích các hàm đệ quy

### a. Hàm `clean(text)`
* **Trường hợp cơ sở (Base case):** `text == ""`, trả về `""`.
* **Bước đệ quy (Recursive step):** Xét ký tự đầu `text[0]`. Nếu là dấu cách `' '` hoặc gạch ngang `'-'`, bỏ qua và trả về `clean(text[1:])`; ngược lại trả về `text[0].upper() + clean(text[1:])`.
* **Tính dừng:** Mỗi lần gọi đệ quy, chuỗi `text[1:]` giảm đi 1 ký tự. Với chuỗi dài $N$ hữu hạn, sau $N$ bước chuỗi rỗng và chạm điều kiện dừng.

### b. Hàm `luhn_sum(digits, double)`
* **Trường hợp cơ sở:** `digits == ""`, trả về `0`.
* **Bước đệ quy:** Xử lý từ phải sang trái bằng cách lấy chữ số cuối `d = int(digits[-1])`. Nếu `double == True`, tính `val = d * 2` (nếu `val > 9` thì `val -= 9`); ngược lại `val = d`. Cộng `val` với `luhn_sum(digits[:-1], not double)`.
* **Tính dừng:** Độ dài chuỗi `digits[:-1]` giảm 1 sau mỗi lần gọi cho tới khi rỗng.

**Chạy tay `luhn_sum("8402193752", False)` từng tầng:**
1. `luhn_sum("8402193752", False)` -> chữ số `'2'`, `double=False` -> cộng `2` + `luhn_sum("840219375", True)`
2. `luhn_sum("840219375", True)` -> chữ số `'5'`, `double=True` ($5 \times 2 = 10 > 9 \rightarrow 1$) -> cộng `1` + `luhn_sum("84021937", False)`
3. `luhn_sum("84021937", False)` -> chữ số `'7'`, `double=False` -> cộng `7` + `luhn_sum("84021