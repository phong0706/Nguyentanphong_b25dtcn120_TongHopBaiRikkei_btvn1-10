# PHÂN TÍCH LỖI — BÀI 6: LỖI CHIA LÔ ĐƠN HÀNG CHO KHO TRONG NGÀY SALE SHOPEE

## 1. Kiểu dữ liệu của `batch / 2`, biểu thức chia đôi làm tròn lên số nguyên và kiểm tra với 625 đơn
- Trong Python 3, phép chia `/` luôn trả về **số thực (`float`)** (ví dụ `1000 / 2` cho `500.0`, `625 / 2` cho `312.5`).
- Để chia đôi làm tròn lên mà chỉ dùng **số nguyên** (`int`), với số đơn nguyên không âm `x`:
  $$(x + 1) // 2$$
- Kiểm tra với **625 đơn**:
  - Nửa lớn hơn nhận thêm 1 đơn: `(625 + 1) // 2 = 626 // 2 = 313` đơn.
  - Nửa còn lại: `625 - 313 = 312` đơn.
  - Tổng: `313 + 312 = 625` đơn (không mất đơn, đều là số nguyên).

## 2. Chạy tay với 1.000 đơn, sức chứa 500 — tại sao thừa một lần chia và cách sửa điều kiện
- Khởi đầu: `batch = 1000`, `splits = 0`, `capacity = 500`.
- **Lượt 1:** `batch >= 500` (`1000 >= 500`) là `True` $\rightarrow$ chia đôi thành `500`, `splits = 1`.
- **Lượt 2 (lỗi):** `batch >= 500` (`500 >= 500`) vẫn là `True` vì dùng dấu `>=` (lớn hơn hoặc bằng), nên lô đã đạt sức chứa `500` vẫn bị chia tiếp thành `250`, `splits = 2` (thừa 1 lần chia).
- **Cách sửa:** Đổi điều kiện vòng lặp thành **`while batch > capacity:`** (chỉ chia tiếp khi lô hiện tại vẫn **lớn hơn hẳn** sức chứa `capacity`). Khi `batch == capacity`, dừng chia ngay.

## 3. Khi `capacity = 0`: bảng vài lượt đầu, lý do vòng lặp không dừng và kiểm tra trước vòng lặp
- Giả sử `batch = 100`, `capacity = 0`:
  - Lượt 1: `batch > 0` (`100 > 0`) đúng $\rightarrow$ `batch = 50`, `splits = 1`.
  - Lượt 2: `batch > 0` (`50 > 0`) đúng $\rightarrow$ `batch = 25`, `splits = 2`.
  - Lượt 3: `batch > 0` (`25 > 0`) đúng $\rightarrow$ `batch = 13`, `splits = 3`.
  - Lượt 4: `batch > 0` (`13 > 0`) đúng $\rightarrow$ `batch = 7`, `splits = 4`.
  - ... tiếp tục giảm dần cho đến `batch = 1`, rồi `(1 + 1) // 2 = 1` mãi mãi.
- **Vì sao không bao giờ dừng (dù dùng `/` hay `//`):** Với `capacity <= 0`, giá trị `batch` dương giảm dần về `1` (hoặc `0` với `/`), khi đạt `1` thì `(1 + 1) // 2` vẫn bằng `1` (hoặc `1 / 2` giảm tiệm cận `0` nhưng `> 0`), nên điều kiện tiếp tục chia luôn đúng $\rightarrow$ lặp vô hạn.
- **Kiểm tra trước vòng lặp:** Kiểm tra `if capacity <= 0: return None` ngay đầu hàm.

## 4. Bảng số lần chia đôi với sức chứa 500 và mức tăng khi $n$ gấp 10 lần
| Số đơn $n$ | Sức chứa `capacity` | Số lần chia `splits` | Lô lớn nhất sau chia |
| :---: | :---: | :---: | :---: |
| `1.000` | `500` | `1` | `500` |
| `10.000` | `500` | `5` | `313` |
| `100.000` | `500` | `8` | `391` |
| `1.000.000` | `500` | `11` | `489` |

- Khi $n$ tăng **10 lần** (từ `10.000` lên `100.000` hoặc từ `100.000` lên `1.000.000`), số lần chia tăng thêm khoảng **3 lần** (vì $\log_2 10 \approx 3,32$; với `1.000` lên `10.000` tăng thêm `4` lần do ngưỡng chia đôi đầu tiên là `1.000` chứ không phải `500`).

## 5. Vì sao Big-O là `O(log n)` thay vì `O(n)` và không cần ghi cơ số `log`
- Mỗi vòng lặp chia đôi kích thước lô hiện tại (giảm khoảng một nửa sau mỗi bước) cho đến khi `batch <= capacity`, nên số bước tăng theo **logarit** của $n$, tức $O(\log n)$, chứ không tăng tuyến tính theo $n$.
- Trong ký hiệu Big-O, các cơ số logarit khác nhau chỉ sai khác nhau một hằng số nhân ($\log_a n = \frac{\log_b n}{\log_b a}$). Vì Big-O bỏ qua hằng số nhân nên không cần ghi cơ số.

## 6. Ước lượng và kiểm chứng với `8.000.000` đơn (`capacity = 500`)
- **Ước lượng không chạy chương trình:** Với `1.000.000` đơn chia `11` lần; tăng thêm `8` lần ($8.000.000 = 8 \times 1.000.000$, tức thêm $\log_2 8 = 3$ lần chia đôi) $\rightarrow$ ước lượng khoảng **$11 + 3 = 14$ lần chia**.
- **Kiểm chứng:** `split_batches(8000000, 500)` trả về `(14, 489)` — khớp chính xác **14 lần chia** (với lô lớn nhất là `489`).