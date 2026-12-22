# Phân tích lỗi bộ đếm phép so sánh

## 1. Mỗi dòng `dem += 1` đang đếm gì?

| Hàm | Vị trí sai | Thực chất đang đếm | Sửa |
|---|---|---|---|
| selection_sort_dem | Vòng ngoài | Số lượt (luôn n − 1) | Đưa vào vòng trong, ngay trên `if` |
| bubble_sort_dem | Trong khối `if` | Số lần đổi chỗ | Đưa lên ngay trên `if` |
| insertion_sort_dem | Trong thân `while` | Số lần dịch | Tách `a[j] > key` khỏi điều kiện `while`, đếm ngay trên nó |

## 2. Chạy tay Selection sort trên [12, 18, 25, 31, 40]

| Lượt (i) | Số lần vòng trong chạy |
|---|---|
| 0 | 4 |
| 1 | 3 |
| 2 | 2 |
| 3 | 1 |

Tổng số phép so sánh thật: 4 + 3 + 2 + 1 = **10**. Mã cũ báo 4 (số lượt).

## 3. Chạy tay Bubble sort trên [12, 25, 18, 31, 40]

| Lượt | Cặp được so | Đổi chỗ? | List sau đó |
|---|---|---|---|
| 1 | (12, 25) | Không | [12, 25, 18, 31, 40] |
| 1 | (25, 18) | **Có** | [12, 18, 25, 31, 40] |
| 1 | (25, 31) | Không | [12, 18, 25, 31, 40] |
| 1 | (31, 40) | Không | [12, 18, 25, 31, 40] |
| 2 | (12, 18) | Không | [12, 18, 25, 31, 40] |
| 2 | (18, 25) | Không | [12, 18, 25, 31, 40] |
| 2 | (25, 31) | Không | [12, 18, 25, 31, 40] |

Lượt 2 không đổi chỗ nên dừng sớm. Số thật là **7**, mã cũ báo **1**.

## 4. Chạy tay Insertion sort trên [12, 25, 18, 31, 40]

| i | key | Các lần so | Lối ra của vòng dịch | Số lần so |
|---|---|---|---|---|
| 1 | 25 | 12 > 25: sai | So sánh sai | 1 |
| 2 | 18 | 25 > 18: đúng (dịch); 12 > 18: sai | So sánh sai | 2 |
| 3 | 31 | 25 > 31: sai | So sánh sai | 1 |
| 4 | 40 | 31 > 40: sai | So sánh sai | 1 |

Cả 4 lượt đều dừng vì `a[j] > key` sai, không lượt nào dừng vì `j < 0`. Mã cũ **không đếm** lần so làm vòng dừng, nên báo 1 thay vì **5**.

## 5. Vì sao dòng xếp ngược vẫn đúng?

Khi list xếp ngược (các giá khác nhau):

- Bubble: lần so nào cũng dẫn đến đổi chỗ, nên số lần đổi chỗ bằng số phép so sánh.
- Insertion: lần so nào cũng đúng và dẫn đến dịch. Vòng dịch luôn dừng vì `j < 0`, nên không có lần so sai nào bị bỏ sót.

Vì vậy chỉ kiểm thử bằng list xếp ngược thì không phát hiện được lỗi.

## 6. Bảng sau khi sửa (n = 5)

| Dữ liệu | Selection | Bubble | Insertion | Nên dùng |
|---|---|---|---|---|
| Đã xếp | 10 | 4 | 4 | Insertion (Bubble có cờ cũng được) |
| Gần xếp xong | 10 | 7 | 5 | Insertion |
| Xáo trộn | 10 | 9 | 8 | Insertion |
| Xếp ngược | 10 | 10 | 10 | Selection, nếu muốn ít lần ghi |

Với list xếp ngược, ba thuật toán hòa nhau về số phép so sánh. Selection được chọn nhờ tiêu chí phụ: tối đa n − 1 lần đổi chỗ, trong khi Bubble đổi chỗ 10 lần và Insertion dịch 10 lần.

Lưu ý: dòng "xáo trộn" chỉ là một mẫu 5 phần tử. Với list lớn, cả ba đều tốn cỡ n² trên dữ liệu ngẫu nhiên, nên dùng `sort()` có sẵn của Python.

## 7. Nếu đếm cả điều kiện `j >= 0`

Chỉ Insertion sort có điều kiện này. Mỗi lượt, số lần kiểm tra `j >= 0` bằng số lần dịch cộng 1.

| Dữ liệu (n = 5) | Chỉ so phần tử | Tính cả `j >= 0` |
|---|---|---|
| Đã xếp | 4 | 8 |
| Gần xếp xong | 5 | 10 |
| Xáo trộn | 8 | 17 |
| Xếp ngược | 10 | 24 |

- Đã xếp: 2(n − 1). Gấp đôi n thì số đếm tăng khoảng **2 lần**.
- Xếp ngược: n² − 1. Gấp đôi n thì số đếm tăng khoảng **4 lần**.

Con số cụ thể thay đổi, nhưng kết luận về tốc độ tăng **không đổi**.

## 8. Bốn bộ dữ liệu thử

| Bộ dữ liệu | Selection | Bubble | Insertion |
|---|---|---|---|
| `[]` | 0 | 0 | 0 |
| `[7]` | 0 | 0 | 0 |
| `list(range(100))` | 4950 | 99 | 99 |
| `list(range(100, 0, -1))` | 4950 | 4950 | 4950 |