# PHÂN TÍCH LỖI — BÀI 8: LỖI XEM LỊCH SỬ ĐƠN HÀNG THEO TRANG TRÊN SHOPEE

## 1. Công thức số trang làm tròn lên bằng phép tính số nguyên
- Với `n_orders = 7` và `size = 3`, `7 // 3` bằng **`2`** (vì phép chia lấy nguyên làm tròn xuống, bỏ phần dư `1` đơn nên thiếu mất trang cuối).
- Công thức tính số trang làm tròn lên chỉ dùng phép chia nguyên (với `n_orders >= 0` và `size > 0`):
  $$\text{total\_pages} = \frac{\text{n\_orders} + \text{size} - 1}{\text{size}} \quad (\text{tức } \text{(n\_orders + size - 1) // size})$$
- Kiểm tra công thức:
  - **6 đơn, size 3:** `(6 + 3 - 1) // 3 = 8 // 3 = 2` trang.
  - **7 đơn, size 3:** `(7 + 3 - 1) // 3 = 9 // 3 = 3` trang.
  - **0 đơn, size 3:** `(0 + 3 - 1) // 3 = 2 // 3 = 0` trang.

## 2. Giá trị `start` ở trang 1, vị trí đơn mới nhất và cách sửa
- Với `page = 1` và `size = 3`, mã cũ tính `start = page * size = 3`, khiến trang 1 bỏ qua 3 đơn mới nhất và bắt đầu từ `DH8004` thay vì `DH8007`.
- Trong danh sách đảo ngược `newest_first`, đơn mới nhất nằm ở chỉ mục **`0`**.
- Vì trang `page` tính từ `1`, trang 1 ứng với `(page - 1) * size = 0` đơn đã đi qua. Cần sửa thành `start = (page - 1) * size`.

## 3. Vì sao trang 0 hiện ra 3 đơn và điều kiện kiểm tra trang hợp lệ
- Khi `page = 0`, mã cũ tính `start = 0 * 3 = 0`, nên `newest_first[0:3]` cắt đúng 3 phần tử đầu tiên của danh sách đảo ngược (tức 3 đơn mới nhất) dù trang `0` không tồn tại.
- Trước khi lấy đơn, cần kiểm tra:
  - `size <= 0` hoặc `page < 1` hoặc `not orders` (hoặc `start >= len(orders)`), nếu vi phạm thì trả về danh sách rỗng `[]`.

## 4. Số phần tử tạo thêm của `orders[::-1]` và bộ nhớ phụ của `get_page` cũ
- Lát cắt `orders[::-1]` tạo ra một danh sách mới chứa toàn bộ phần tử của `orders`: với khách có `50.000` đơn, nó tạo thêm **`50.000` phần tử** (cùng tham chiếu phần tử trong list mới).
- Bộ nhớ phụ của `get_page` hiện tại là **$O(n)$** (do tạo bản sao đảo ngược kích thước $n$ trước khi cắt trang).

## 5. Lấy trực tiếp đúng `size` phần tử theo thứ tự mới nhất trước và chạy tay trang 2
- Trong `orders` (xếp từ cũ đến mới, độ dài `n = len(orders)`), đơn mới nhất nằm ở cuối (`n - 1`).
- Đơn mới nhất của trang `page` (tính từ `1`, mỗi trang tối đa `size` đơn) nằm ở vị trí:
  $$\text{start\_idx} = n - 1 - (\text{page} - 1) \times \text{size}$$
- Từ vị trí `start_idx`, duyệt lùi về đầu danh sách (`step = -1`) tối đa `size` phần tử (dừng sớm nếu chạm chỉ mục `0` hoặc hết danh sách), chỉ append đúng các phần tử của trang đó vào một list kết quả có tối đa `size` phần tử.
- **Chạy tay với trang 2 (`7` đơn `DH8001`..`DH8007`, `size = 3`):**
  - `n = 7`, `page = 2`, `size = 3`.
  - Vị trí bắt đầu (đơn mới nhất của trang 2): `7 - 1 - (2 - 1) * 3 = 6 - 3 = 3` $\rightarrow$ `orders[3]` là `"DH8004"`.
  - Lấy tối đa 3 đơn đi lùi: `index = 3` (`"DH8004"`), `index = 2` (`"DH8003"`), `index = 1` (`"DH8002"`).
  - Kết quả trang 2: `['DH8004', 'DH8003', 'DH8002']`.

## 6. Bảng độ phức tạp thời gian và bộ nhớ phụ của `get_page`
| Phiên bản `get_page` | Thời gian (Big-O) | Bộ nhớ phụ (Big-O) |
| :--- | :--- | :--- |
| **Trước khi sửa** | $O(n)$ (do đảo ngược toàn bộ list $n$ phần tử) | $O(n)$ (do `orders[::-1]` tạo list độ dài $n$) |
| **Sau khi sửa** | $O(\text{size})$ (chỉ duyệt lùi tối đa `size` phần tử của trang) | $O(\text{size})$ (list kết quả chỉ chứa tối đa `size` phần tử) |