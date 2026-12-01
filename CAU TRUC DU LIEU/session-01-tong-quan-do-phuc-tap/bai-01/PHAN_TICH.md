# PHÂN TÍCH LỖI — BÀI 2: LỖI ĐẾM SỐ BƯỚC TRONG BÁO CÁO DOANH THU SHOPEE

## 1. Số bước của `total_revenue` với $n$ đơn và biến `steps` hiện tại
Theo quy ước đếm của Lesson 02 (mỗi dòng lệnh thực thi là 1 bước; không tính dòng `for` và các dòng tăng `steps`):
- `total = 0`: thực hiện **1** lần $\rightarrow$ **1** bước.
- `total += order["amount"]` (trong thân vòng lặp): thực hiện **$n$** lần $\rightarrow$ **$n$** bước.
- `return total, steps`: thực hiện **1** lần $\rightarrow$ **1** bước.

Tổng số bước đúng là:
$$f(n) = 1 + n + 1 = n + 2$$

Trong mã hiện tại:
- `steps` được khởi tạo bằng `0`, chỉ có duy nhất một lệnh `steps += 1` nằm **ngoài** vòng lặp ngay trước `return`, nên biến `steps` chỉ đếm được **1** bước duy nhất (tương ứng đúng 1 lần chạy của lệnh `steps += 1` trước khi trả kết quả).

## 2. Vị trí đặt `steps += 1` cho `total_revenue`
- Đặt `steps += 1` ở ngoài vòng lặp khiến nó chỉ chạy **1 lần** dù $n = 10$ hay $n = 1.000$.
- Cần đặt `steps += 1` ở **mỗi dòng lệnh được thực thi**:
  1. **1** lần sau dòng khởi tạo `total = 0`.
  2. **1** lần bên trong thân vòng lặp `for order in orders:` (ngay sau `total += order["amount"]`) để đếm mỗi lượt cộng tiền.
  3. **1** lần ngay trước `return total, steps` để đếm dòng `return`.

## 3. Số lần chạy từng dòng và hàm số bước $f(n, k)$ của `count_big_orders`
Với $n$ đơn hàng và trong đó có $k$ đơn lớn ($0 \le k \le n$):
- Khởi tạo `count = 0`: **1** bước.
- Dòng `if order["amount"] >= threshold:`: chạy ở mọi lượt lặp $\rightarrow$ **$n$** bước.
- Dòng `count += 1` (bên trong `if`): chỉ chạy khi điều kiện đúng $\rightarrow$ **$k$** bước.
- Dòng `return count, steps`: **1** bước.

Biểu thức tổng số bước theo $n$ và $k$:
$$f(n, k) = 1 + n + k + 1 = n + k + 2$$

## 4. Giá trị nhỏ nhất và lớn nhất của `count_big_orders` với $n = 1.000$
Áp dụng công thức $f(1000, k) = 1000 + k + 2 = 1002 + k$ với $0 \le k \le 1000$:
- **Số bước nhỏ nhất:** **$1.002$ bước** — xảy ra khi **$k = 0$** (tất cả $1.000$ đơn đều nhỏ hơn `threshold`, nhánh `if` không đúng lần nào).
- **Số bước lớn nhất:** **$2.002$ bước** — xảy ra khi **$k = 1.000$** (cả $1.000$ đơn đều lớn hơn hoặc bằng `threshold`, nhánh `if` đều đúng).

## 5. Đơn giá trị đúng bằng `500.000đ` và lỗi điều kiện
- Theo yêu cầu nghiệp vụ, đơn lớn là đơn có giá trị **từ `500.000đ` trở lên**, nên đơn đúng `500.000đ` **là** đơn lớn.
- Trong mã cũ, điều kiện `if order["amount"] > threshold:` dùng toán tử `>` (lớn hơn hẳn) thay vì `>=` (lớn hơn hoặc bằng), khiến đơn bằng đúng `500.000đ` bị bỏ sót.

## 6. Rút gọn Big-O và lý do hai hàm có cùng Big-O
- Rút gọn `"O(n + 2)"` $\rightarrow$ **`"O(n)"`**.
- Rút gọn `"O(2n + 2)"` $\rightarrow$ **`"O(n)"`**.
- **Giải thích:** Ký hiệu Big-O mô tả tốc độ tăng trưởng tiệm cận của số bước khi $n$ lớn, bỏ qua các hằng số cộng thêm và hệ số nhân khác $0$ của số hạng bậc cao nhất. Dù $n + 2$, $n + k + 2$ hay $2n + 2$ có số bước cụ thể khác nhau ở từng kích thước dữ liệu, tất cả đều tăng **tuyến tính** theo $n$, nên đều thuộc lớp độ phức tạp $O(n)$.

## 7. Khi tăng từ $1.000$ lên $10.000$ đơn
- Với `total_revenue`, số bước tăng từ $1.000 + 2 = 1.002$ lên $10.000 + 2 = 10.002$.
- Tỷ lệ tăng là $\frac{10002}{1002} \approx \mathbf{10}$ **lần** (tăng khoảng 10 lần).