# Phân tích lỗi - Bài 3: Hàng chờ đặt xe GrabCar tại sân bay

## 1. Chạy tay kịch bản với mã hiện tại

Giả sử hàng đợi ban đầu rỗng: `[]`.

1. `q.join("YC01")` -> hàng: `["YC01"]`
2. `q.join("YC02")` -> hàng: `["YC01", "YC02"]`
3. `q.join("YC03")` -> hàng: `["YC01", "YC02", "YC03"]`
4. `q.join("YC04")` -> hàng: `["YC01", "YC02", "YC03", "YC04"]`
5. `q.serve()` lần 1 -> gọi `self._items.pop()` lấy phần tử cuối `"YC04"` -> hàng còn: `["YC01", "YC02", "YC03"]`
6. `q.serve()` lần 2 -> gọi `self._items.pop()` lấy phần tử cuối `"YC03"` -> hàng còn: `["YC01", "YC02"]`
7. `q.position("YC04")` -> gọi `self._items.index("YC04")` -> **gây lỗi `ValueError: 'YC04' is not in list`** vì `"YC04"` đã bị lấy ra ở bước 5.

**Thao tác làm sai thứ tự phục vụ:**
- Phương thức `serve()` đang dùng `self._items.pop()`, thao tác này lấy và xóa phần tử **cuối danh sách** (LIFO - vào sau ra trước), vi phạm quy định FIFO (ai đặt trước được phục vụ trước - lấy phần tử ở đầu hàng, chỉ số `0`).

## 2. Viết lại `serve()` và phân tích độ phức tạp (Big-O)

- Cách sửa theo quy định FIFO: kiểm tra nếu `not self._items` (hoặc `len(self._items) == 0`) thì trả về `None`; ngược lại trả về `self._items.pop(0)`.
- **Độ phức tạp của `list.pop(0)`:** `O(n)` trong trường hợp xấu nhất (với `n` là số phần tử hiện có trong danh sách), do sau khi lấy phần tử đầu tiên (chỉ số `0`), Python phải dời `n - 1` phần tử còn lại sang trái một vị trí.
- **Khi hàng có 300 người:** mỗi lần `serve()` phải dời tối đa khoảng `299` tham chiếu (rất nhanh trong thực tế, khoảng vài trăm bước dịch chuyển).
- **Khi hàng có 200.000 người:** mỗi lần `serve()` phải dời tối đa gần `200.000` tham chiếu (`O(n)`). Nếu gọi `serve()` liên tục cho toàn bộ hàng (`n` lần), tổng chi phí sẽ là `O(n^2)` (xấp xỉ `2 * 10^10` thao tác dịch chuyển), gây trễ rõ rệt và dễ làm nghẽn xử lý ở giờ cao điểm.

## 3. Phân tích lỗi ở `position(code)`

- **Vì sao trả về số nhỏ hơn thực tế một đơn vị:** `list.index(code)` trả về **chỉ số (index)** đếm từ `0`, trong khi yêu cầu bài toán quy định **số thứ tự** đếm từ `1` (người đứng đầu ở index `0` có số thứ tự là `1`). Do đó cần cộng thêm `1` (`index + 1`).
- **Khi mã không có trong hàng:** `self._items.index(code)` sẽ ném ra ngoại lệ `ValueError` thay vì trả về `None`.

## 4. Phân tích lỗi ở `cancel(code)`

- **Khi nào báo lỗi:** `self._items.remove(code)` sẽ ném ra `ValueError` khi `code` không tồn tại trong `self._items` (ví dụ: mã chưa từng vào hàng, mã đã bị phục vụ trước đó, hoặc mã đã bị hủy rồi).
- **Cách sửa để trả về `False`:** kiểm tra sự tồn tại của `code` trong `self._items` trước khi xóa (ví dụ `if code not in self._items: return False`, sau đó gọi `self._items.remove(code)` và trả về `True`), hoặc dùng khối `try ... except ValueError: return False`.

## 5. Số phần tử xét trong trường hợp xấu nhất của `position` và `cancel` (bản sửa)

Giả sử danh sách có `n` phần tử:
- **`position(code)`:** trong trường hợp xấu nhất (phần tử nằm ở cuối danh sách hoặc không tồn tại trong danh sách), thao tác duyệt/tìm kiếm xét tối đa **`n` phần tử** (độ phức tạp thời gian `O(n)`). (Nếu dùng `remove(code)` sau khi đã kiểm tra, thao tác cũng quét tối đa `n` phần tử để tìm và dời phần tử sau nó).
- **`cancel(code)`:** trong trường hợp xấu nhất (mã nằm ở cuối danh sách hoặc không có trong danh sách), thao tác kiểm tra tồn tại và tìm vị trí để xóa xét tối đa **`n` phần tử** (độ phức tạp thời gian `O(n)`).

## 6. Bốn bộ dữ liệu thử và kết quả mong đợi

1. **Hàng rỗng:**
   - Thao tác: tạo `q = RideQueue()`, gọi `q.serve()`, `q.position("YC01")`, `q.cancel("YC01")`, `q.size()`.
   - Kết quả mong đợi: `serve()` trả `None`, `position("YC01")` trả `None`, `cancel("YC01")` trả `False`, `size()` trả `0`.
2. **Hủy mã không có:**
   - Thao tác: `q` chứa `["YC01", "YC02"]`, gọi `q.cancel("YC99")`.
   - Kết quả mong đợi: trả `False`, hàng vẫn giữ nguyên `["YC01", "YC02"]` (`size()` bằng `2`).
3. **Mã đứng đầu:**
   - Thao tác: `q` chứa `["YC01", "YC02", "YC03"]`, gọi `q.position("YC01")` hoặc `q.cancel("YC01")`.
   - Kết quả mong đợi: `position("YC01")` trả `1`; nếu `cancel("YC01")` thì trả `True` và `"YC02"` trở thành người đứng đầu (vị trí `1`).
4. **Mã đứng cuối:**
   - Thao tác: `q` chứa `["YC01", "YC02", "YC03"]`, gọi `q.position("YC03")` hoặc `q.cancel("YC03")`.
   - Kết quả mong đợi: `position("YC03")` trả `3`; nếu `cancel("YC03")` thì trả `True` và hàng còn `["YC01", "YC02"]` (`size()` bằng `2`).