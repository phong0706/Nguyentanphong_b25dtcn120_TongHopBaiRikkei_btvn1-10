# Phân tích và Thiết kế: Highlands Membership CLI

## 1. Input / Output & Xử lý ngoại lệ (Edge Cases)

* **Chức năng 1 — Xem lịch sử và điểm:**
  * *Input:* Danh sách hóa đơn `bills` (list các số nguyên).
  * *Output (Thường):* In danh sách từng hóa đơn theo số thứ tự kèm định dạng tiền tệ (`45.000đ`), sau đó in tổng điểm và hạng thẻ (`Điểm: <p> - Hạng: <hạng>`).
  * *Bẫy 1 (Lịch sử rỗng):* Nếu `bills` rỗng, in `Chưa có hóa đơn nào.`.
  * *Bẫy 2 (Hóa đơn < 10.000đ):* Chia lấy nguyên `bill // 10000` tự động trả về `0` điểm; đúng `10.000đ` trả về `1` điểm.

* **Chức năng 2 — Thêm hóa đơn:**
  * *Input:* Chuỗi nhập từ bàn phím cho số tiền hóa đơn.
  * *Output (Thường):* Chuyển sang số nguyên, thêm vào cuối danh sách `bills`, tính lại tổng điểm mới và in `Đã thêm hóa đơn <tiền>. Điểm mới: <p>.`.
  * *Bẫy 3 (Số tiền sai):* Nếu không phải số nguyên hoặc nằm ngoài khoảng `[1.000, 5.000.000]`, không thêm vào danh sách và in `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000`.

* **Chức năng 3 — Đếm hóa đơn lớn:**
  * *Input:* Danh sách `bills` và chuỗi nhập từ bàn phím cho ngưỡng tiền.
  * *Output (Thường):* Đếm số lượng hóa đơn `>= ngưỡng` và in `Có <k> hóa đơn từ <ngưỡng> trở lên.`.
  * *Bẫy 1 (Lịch sử rỗng):* Trả về `0` hóa đơn.
  * *Bẫy 3 (Ngưỡng sai):* Nếu ngưỡng không phải số nguyên dương (`<= 0` hoặc không phải số nguyên), in `Lỗi: Ngưỡng phải là số nguyên dương`.

* **Chức năng 4 — Hóa đơn lớn nhất:**
  * *Input:* Danh sách `bills`.
  * *Output (Thường):* Tìm giá trị lớn nhất bằng đệ quy và in `Hóa đơn lớn nhất: <tiền>`.
  * *Bẫy 1 (Lịch sử rỗng):* Hàm trả về `None`, chương trình in `Chưa có hóa đơn nào.`.

* **Chức năng 5 & Menu chính:**
  * *Chọn 5:* In `Cảm ơn quý khách. Hẹn gặp lại!` và kết thúc vòng lặp.
  * *Bẫy 4 (Menu sai):* Nhập ngoài `1` đến `5` in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hiển thị lại menu.

---

## 2. Phân tích các hàm đệ quy

### a. Hàm `total_points(bills)`
* **Trường hợp cơ sở (Base case):** `bills` rỗng (`not bills`), trả về `0`.
* **Bước đệ quy (Recursive step):** Lấy điểm của phần tử đầu tiên `bills[0] // 10000` cộng với `total_points(bills[1:])`.
* **Tính dừng:** Mỗi lần gọi đệ quy, kích thước danh sách `bills[1:]` giảm đi 1 phần tử. Vì độ dài danh sách là hữu hạn ($N \ge 0$), sau $N$ bước danh sách chắc chắn rỗng và chạm trường hợp cơ sở.

**Chuỗi lời gọi của `total_points([45000, 120000, 59000])`:**
```text
total_points([45000, 120000, 59000])
 ├── 4 + total_points([120000, 59000])
 │        ├── 12 + total_points([59000])
 │        │         ├── 5 + total_points([])
 │        │         │        └── returns 0
 │        │         └── returns 5 + 0 = 5
 │        └── returns 12 + 5 = 17
 └── returns 4 + 17 = 21