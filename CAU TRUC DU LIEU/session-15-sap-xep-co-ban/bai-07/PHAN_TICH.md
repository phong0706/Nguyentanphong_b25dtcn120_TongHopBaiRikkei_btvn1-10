# Phân tích lỗi `insert_sorted`

## 1. Thêm 89 vào [49, 79, 99, 99, 149] (mã cũ)

Sau `append`: [49, 79, 99, 99, 149, 89], `j = 4`.

| j | So sánh | Thao tác |
|---|---|---|
| 4 | 149 >= 89: đúng | 149 sang ô 5 |
| 3 | 99 >= 89: đúng | 99 sang ô 4 |
| 2 | 99 >= 89: đúng | 99 sang ô 3 |
| 1 | 79 >= 89: sai | Dừng |

89 được đặt vào ô `j + 1 = 2` (đúng), nhưng hàm trả về `j = 1` (sai).

## 2. Thêm 29

Bảng trước khi thêm: [49, 79, 89, 99, 99, 99, 149]. Vòng dịch chạy từ `j = 6` xuống `j = 1`, dịch 149, 99, 99, 99, 89, 79. Khi `j = 0`, điều kiện `j > 0` sai nên vòng dừng mà **chưa so 29 với 49**. 29 được đặt vào ô 1. Hàm trả về 0, trong khi vị trí thật của món mới là 1.

## 3. Thêm 99 khi đã có hai món 99

Bảng trước khi thêm: [49, 79, 89, 99, 99, 149]. Do `>=`, cả hai món 99 cũ bị dịch, món mới vào ô **3** (hàm báo 2). Theo quy tắc, nó phải ở ô **5**. Dòng gây khác biệt là `while j > 0 and board[j] >= price`; phải dùng `>`.

## 4. Vị trí trả về

`return j` sai vì ô được đặt giá mới là `j + 1`. Với bảng trống, sau `append` có `j = 1 - 2 = -1`, vòng không chạy, giá vào ô 0 nhưng hàm trả về −1.

## 5. Có 3 lỗi

| Lỗi | Sửa | Dữ liệu nhỏ nhất làm lộ lỗi |
|---|---|---|
| `j > 0` | `j >= 0` | [2], thêm 1: ra [2, 1] |
| `>=` | `>` | [1], thêm 1: món mới phải ở ô 1 |
| `return j` | `return j + 1` | [], thêm 1: trả về −1 |

Với lỗi `>=`, dữ liệu trên áp dụng khi hai lỗi kia đã sửa. Trên mã cũ, `j > 0` che mất nó; cần ít nhất [1, 2] thêm 2 thì món cũ mới bị dịch.

## 6. Số phép so sánh sau khi sửa

Chỉ đếm phép so `board[j] > price`, với n ≥ 1:

- **Ít nhất 1:** giá mới không nhỏ hơn món cuối (đứng cuối bảng).
- **Nhiều nhất n:** giá mới nhỏ hơn món ở ô 1 (vào ô 0 hoặc ô 1). Khi n = 1 thì luôn là 1.

Bảng trống tốn 0 phép so sánh.

## 7. So với chạy lại Insertion sort cả bảng

Thêm vào cuối rồi xếp lại: n món cũ đã xếp tốn n − 1 phép so, sau đó mới đến món mới tốn k phép so. Tổng là n − 1 + k. Chèn một lượt chỉ tốn k, **tiết kiệm n − 1** phép so.

## 8. Năm bộ dữ liệu thử

| Trường hợp | Bảng, giá thêm | Mong đợi | Kết quả thật |
|---|---|---|---|
| Bảng trống | [], 59 | [59], ô 0 | Đúng như mong đợi |
| Rẻ nhất | [49, 79], 29 | [29, 49, 79], ô 0 | Đúng như mong đợi |
| Đắt nhất | [49, 79], 199 | [49, 79, 199], ô 2 | Đúng như mong đợi |
| Trùng giá | [49, 99, 99], 99 | [49, 99, 99, 99], ô 3 | Đúng như mong đợi |
| Ở giữa | [49, 99], 79 | [49, 79, 99], ô 1 | Đúng như mong đợi |