# Phân tích lỗi - Bài 8: Lỗi công cụ ước lượng chi phí thao tác trên hàng đơn GrabFood

## 1. Minh họa các thao tác trên list ["A", "B", "C", "D", "E", "F"] (n = 6)

Chỉ số hiện tại của danh sách:
- Index:   `0`    `1`    `2`    `3`    `4`    `5`
- Giá trị: `"A"`  `"B"`  `"C"`  `"D"`  `"E"`  `"F"`

### a) `pop(0)`
- Lấy phần tử `"A"` ở index `0`; 5 phần tử sau nó phải dời sang trái 1 vị trí:
  - `"B"` (1 -> 0), `"C"` (2 -> 1), `"D"` (3 -> 2), `"E"` (4 -> 3), `"F"` (5 -> 4).
- Số tham chiếu phải dịch thực tế: `6 - 0 - 1 = 5`.
- Công thức trong mã hiện tại: `n - i` = `6 - 0 = 6` -> **sai** (lớn hơn thực tế `1` vì thiếu `- 1`).

### b) `pop(5)`
- Lấy phần tử `"F"` ở cuối danh sách (index `5`); không có phần tử nào đứng sau index `5` để dời trái.
- Số tham chiếu phải dịch thực tế: `6 - 5 - 1 = 0`.
- Công thức trong mã hiện tại: `n - i` = `6 - 5 = 1` -> **sai** (lớn hơn thực tế `1` vì thiếu `- 1`).

### c) `insert(0, x)`
- Chèn `x` vào đầu danh sách (index `0`); cả 6 phần tử hiện có đều phải dời sang phải 1 vị trí:
  - `"A"` (0 -> 1), `"B"` (1 -> 2), `"C"` (2 -> 3), `"D"` (3 -> 4), `"E"` (4 -> 5), `"F"` (5 -> 6).
- Số tham chiếu phải dịch thực tế: `6 - 0 = 6`.
- Công thức trong mã hiện tại: `n - i - 1` = `6 - 0 - 1 = 5` -> **sai** (nhỏ hơn thực tế `1` vì thừa `- 1`).

### d) `insert(6, x)`
- Chèn `x` vào cuối danh sách (index `6`, sau `"F"`); 6 phần tử đầu giữ nguyên, 0 phần tử phải dời.
- Số tham chiếu phải dịch thực tế: `6 - 6 = 0`.
- Công thức trong mã hiện tại: `n - i - 1` = `6 - 6 - 1 = -1` -> **sai** (nhỏ hơn thực tế `1` và bị âm vì thừa `- 1`).

## 2. Phân tích `pop(-1)` trong mã hiện tại

- Trong mã hiện tại với `n = 6, i = -1`: điều kiện `-6 <= -1 < 6` thỏa mãn, nên hàm trả về `n - i` = `6 - (-1) = 7` (vì trừ đi số âm thành cộng thêm `1`).
- Trước khi áp công thức của `pop(i)` với chỉ số hợp lệ `0 <= idx < n`, chỉ số âm `i = -1` phải được quy đổi thành chỉ số dương tương ứng:
  - `idx = i + n` = `-1 + 6 = 5` (chỉ số của phần tử cuối `"F"`).
- Khi áp dụng đúng công thức số tham chiếu dịch cho `pop` tại `idx = 5`:
  - `n - idx - 1` = `6 - 5 - 1 = 0` tham chiếu.

## 3. Phân tích `insert(99, x)` ra số âm và kết quả sau khi kẹp chỉ số

- Trong mã hiện tại với `n = 6, i = 99`:
  - Bước kẹp chỉ số đặt `i = n` -> `i = 6`.
  - Sau đó mã lại tính `n - i - 1` = `6 - 6 - 1 = -1`, gây ra số tham chiếu âm (`-1`) vô lý.
- Quy tắc kẹp chỉ số chuẩn của `list.insert(i, x)` trên danh sách độ dài `n`:
  - Nếu `i < 0`: `i = max(0, i + n)` (nếu vẫn `< 0` thì kẹp về `0`).
  - Nếu `i > n`: kẹp về `n`.
- Với `insert(99, x)` trên list `6` phần tử: kẹp `i` về `6`, rồi áp dụng công thức đúng `n - i` = `6 - 6 = 0` tham chiếu.

## 4. Vì sao `queue_cost` hiện tại lớn gần gấp đôi và công thức đóng khi `k = n`

- Mã hiện tại tính `k * shift_cost("pop", n, 0)` (cũ là `k * n`), xem như lần nào lấy đầu hàng cũng có `n` phần tử. Thực tế, sau mỗi lần `pop(0)`, kích thước hàng giảm đi `1`:
  - Lần `t = 0`: dịch `n - 1` tham chiếu.
  - Lần `t = 1`: dịch `n - 2` tham chiếu.
  - ...
  - Lần `t = k - 1`: dịch `n - k` tham chiếu.
- Tổng số tham chiếu dịch thực tế khi phục vụ `k` người đầu hàng (với `0 <= k <= n`) là cấp số cộng:
  - Tổng = `(n - 1) + (n - 2) + ... + (n - k)` = `k * (2n - k - 1) / 2`.
- Khi `k = n` (phục vụ hết hàng `n` người), công thức đóng là:
  - Tổng = `n * (n - 1) / 2`.
- Với `n = 200.000`:
  - Kết quả đúng: `200000 * 199999 / 2 = 19.999.900.000` (khoảng `2 * 10^10`).
  - Công thức sai cũ `n * n`: `200.000 * 200.000 = 40.000.000.000` (`4 * 10^10`), gấp đôi thực tế.

## 5. So sánh hai phương án với hàng 200.000 người (`pop(0)` vs đảo hàng một lần + `pop()`)

- **Cách 1 - Phục vụ liên tiếp bằng `pop(0)`:**
  - Tổng số tham chiếu phải dịch: `19.999.900.000` phép dịch.
  - Độ phức tạp thời gian: `O(n^2)` (nếu phục vụ toàn bộ `n` phần tử, mỗi lần tốn `O(n)`).
- **Cách 2 - Đảo hàng một lần rồi phục vụ bằng `pop()`:**
  - Nếu đảo danh sách bằng `list.reverse()` (hoặc đổi chỗ hai đầu): mất `n` bước hoán đổi/đọc ghi (`O(n)`), riêng số phần tử/tham chiếu hoán đổi tối đa khoảng `n` (hoặc `n / 2` cặp hoán đổi tùy cách đếm).
  - Sau khi đảo, mỗi lần `pop()` lấy phần tử cuối danh sách tốn `O(1)` (`0` tham chiếu dời), nên tổng chi phí cho toàn bộ `n` lần `pop()` là `O(n)`.
  - Tổng chi phí toàn cục giảm từ `O(n^2)` xuống `O(n)` — tiết kiệm khổng lồ khi `n = 200.000`.

## 6. Bốn bộ dữ liệu thử và kết quả mong đợi

1. **List rỗng (`n = 0`):**
   - `shift_cost("pop", 0, 0)` -> raise `ValueError("chỉ số không hợp lệ")`.
   - `shift_cost("insert", 0, 0)` -> `0` (kẹp chỉ số về `0`, dịch `0 - 0 = 0`).
   - `queue_cost(0, 5)` -> `0`.
2. **Chỉ số `-n`:**
   - Với `n = 6, i = -6` (`pop`): quy đổi `idx = -6 + 6 = 0` -> `6 - 0 - 1 = 5`.
   - Với `n = 6, i = -6` (`insert`): quy đổi `idx = -6 + 6 = 0` -> `6 - 0 = 6`.
3. **`insert` với chỉ số rất âm (`n = 6, i = -99`):**
   - Kẹp chỉ số về `0` (giống `list.insert(-99, x)` chèn vào đầu list) -> số tham chiếu dịch là `6 - 0 = 6`.
4. **`k` lớn hơn `n` trong `queue_cost` (`n = 5, k = 10`):**
   - Chỉ phục vụ tối đa `5` người (hàng ngắn dần từ `5` xuống `0`), tổng số tham chiếu dịch là `4 + 3 + 2 + 1 + 0 = 10`.