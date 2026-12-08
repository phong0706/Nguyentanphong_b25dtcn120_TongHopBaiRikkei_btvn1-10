# Phân tích và thiết kế: Pharmacity Order Cleanup CLI

## 1. Cấu trúc dữ liệu

Danh sách `orders` gồm các đơn, mỗi đơn là `[mã đơn, trạng thái, số tiền]`.
Trạng thái là `"MOI"` hoặc `"HUY"`. Danh sách giữ đúng thứ tự nhận đơn.

## 2. Input và Output từng chức năng

| Chức năng | Input | Output (thường) | Bẫy và kết quả |
|---|---|---|---|
| 1. Xem danh sách | `orders` | Mỗi đơn một dòng | Không có lỗi nhập liệu |
| 2. Nhận đơn | Mã đơn, số tiền | `Đã nhận đơn PC1010.` | Mã sai dạng: `Lỗi: Mã đơn không hợp lệ`. Số tiền sai: `Lỗi: Số tiền phải là số nguyên dương` |
| 3. Hủy đơn | Mã đơn | `Đã hủy k đơn.` | Không có đơn MOI của mã đó (không có hoặc đã hủy): `Lỗi: Không có đơn đang chờ mã PC...`. Mã sai dạng: `Lỗi: Mã đơn không hợp lệ` |
| 4.1 Bỏ đơn hủy | `orders` | `Đã bỏ k đơn hủy. Còn n đơn.` | Bẫy 1: thứ tự các đơn còn lại không đổi. Bẫy 3: danh sách rỗng trả về 0 |
| 4.2 Gộp đơn trùng | `orders` | `Đã gộp k đơn trùng. Còn n đơn.` | Bẫy 2: `A, B, A` không gộp. Bẫy 3: danh sách rỗng hoặc một đơn không đổi |
| 4.3 Đảo thứ tự | `orders` | `Đã đảo thứ tự danh sách.` | Bẫy 3: một đơn giữ nguyên |
| 5. Thoát | Lựa chọn 5 | `Tạm biệt!` | Lựa chọn ngoài 1–5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Thao tác con trong menu 4 ngoài 1–3 in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.`

## 3. Luồng chương trình

```
orders = make_orders()
lặp:
    in menu chính, đọc lựa chọn
    1: in từng đơn
    2: đọc mã và số tiền; kiểm tra; add_order; in kết quả hoặc lỗi
    3: đọc mã; kiểm tra; cancel_order; in số đơn hủy hoặc lỗi
    4: in menu phụ; đọc thao tác
         1: k = drop_cancelled; in k và số đơn còn lại
         2: k = merge_duplicates; in k và số đơn còn lại
         3: reverse_in_place; in thông báo
    5: thoát
```

Hàm nghiệp vụ chỉ báo lỗi bằng `ValueError`. `main` bắt lỗi và in thông báo, nên chương trình không dừng khi nhập sai.

## 4. Chạy tay `compact`

Dưới đây dùng danh sách minh họa 9 đơn, không phải dữ liệu của `make_orders()`. Khi kiểm tra, hãy thay bằng dữ liệu thật.

Danh sách đầu vào:

| Chỉ số | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| Mã | PC1001 | PC1002 | PC1003 | PC1003 | PC1004 | PC1005 | PC1005 | PC1006 | PC1007 |
| Trạng thái | MOI | HUY | MOI | MOI | MOI | HUY | MOI | HUY | MOI |

`r` đọc từ 0 đến 8, `w` ghi từ 0. Chỉ gán khi đơn là MOI và `w != r`.

| r | Trạng thái | w trước | Có gán? | Gán | w sau |
|---|---|---|---|---|---|
| 0 | MOI | 0 | Không (w = r) | – | 1 |
| 1 | HUY | 1 | – | – | 1 |
| 2 | MOI | 1 | Có | `orders[1] = PC1003` | 2 |
| 3 | MOI | 2 | Có | `orders[2] = PC1003` | 3 |
| 4 | MOI | 3 | Có | `orders[3] = PC1004` | 4 |
| 5 | HUY | 4 | – | – | 4 |
| 6 | MOI | 4 | Có | `orders[4] = PC1005` | 5 |
| 7 | HUY | 5 | – | – | 5 |
| 8 | MOI | 5 | Có | `orders[5] = PC1007` | 6 |

Kết quả: `w = 6` (số đơn MOI), `so_gan = 5`.

Danh sách sau bước này: `[PC1001, PC1003, PC1003, PC1004, PC1005, PC1007 | PC1005, PC1006, PC1007]`. Phần sau dấu `|` (chỉ số 6 đến 8) là dữ liệu cũ. `drop_cancelled` cắt bằng `del orders[6:]`.

Nhận xét: các đơn MOI giữ đúng thứ tự gốc. Số lần gán (5) nhỏ hơn số đơn MOI (6), vì bước đầu tiên không gán khi `w == r`.

## 5. So sánh hai cách bỏ đơn hủy

**Cách 1: `remove` trong vòng lặp.** Mỗi lần xóa một phần tử, mọi phần tử đứng sau nó bị dịch lên một ô. Với `h` đơn hủy và danh sách dài `n`, số lần dịch khoảng `h × n` trong trường hợp xấu. Khi `h` cỡ `n/2` (100.000 trên 200.000 đơn), số phép dịch khoảng `n²/4 ≈ 10^10`. Độ phức tạp: **O(n × h)**, trường hợp xấu là **O(n²)**.

**Cách 2: dồn tại chỗ.** Mỗi đơn được đọc đúng một lần và được ghi nhiều nhất một lần. Vòng lặp có độ phức tạp **O(n)**. Sau đó một lần `del orders[w:]` cắt phần đuôi, mất O(n − w). Tổng cộng **O(n)**.

**Vì sao `del orders[w:]` ở cuối chỉ chạy một lần là chấp nhận được:** việc cắt chỉ xảy ra một lần, chi phí tối đa là n, và các phần tử bị cắt nằm ở cuối nên không phải dịch chuyển phần nào khác. Tổng chi phí vẫn là O(n), và trong vòng lặp không có phép dịch nào.

## 6. Big-O tổng hợp

| Thao tác | Big-O | Ghi chú |
|---|---|---|
| Nhận đơn (`add_order`) | O(1) | `append` vào cuối |
| Hủy đơn (`cancel_order`) | O(n) | Duyệt để tìm mọi đơn cùng mã |
| Bỏ đơn hủy (`drop_cancelled`) | O(n) | Dồn tại chỗ, một lần cắt |
| Gộp đơn trùng (`merge_duplicates`) | O(n) | So với đơn vừa giữ, một lượt |
| Đảo thứ tự (`reverse_in_place`) | O(n) | Khoảng n/2 lần hoán đổi, không cần bộ nhớ phụ |

## 7. Quyết định thiết kế

- `compact` trả về `(số đơn MOI, số lần gán)`. `drop_cancelled` cần số đơn MOI để cắt, còn đề yêu cầu đếm số lần gán. Nếu đề yêu cầu một giá trị trả về khác, hãy điều chỉnh.
- `merge_duplicates` so sánh theo mã đơn, không theo trạng thái hay số tiền, vì đề mô tả đơn trùng là cùng mã được gửi lại.