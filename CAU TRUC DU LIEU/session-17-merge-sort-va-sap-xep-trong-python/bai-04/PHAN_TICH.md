# Phân tích lỗi tìm chuyến

## 1. `by_price` hiện tại
Khóa chỉ là giá `t[2]`:

| Chuyến (thứ tự mở bán) | Giờ | Khóa |
|---|---|---|
| FT105 | 13:00 | 290 |
| FT103 | 09:15 | 250 |
| FT102 | 07:00 | 310 |
| FT108 | 06:30 | 290 |
| FT101 | 05:30 | 250 |
| FT110 | 10:00 | 275 |

Kết quả: FT103, FT101, FT110, FT105, FT108, FT102.

FT103 và FT101 có khóa bằng nhau (250). Sắp xếp của Python ổn định nên giữ thứ tự trong list vào, mà FT103 mở bán trước FT101. Giờ khởi hành không nằm trong khóa nên không được xét.

## 2. Vì sao mất thứ tự mở bán
Dòng `trips.sort(key=lambda t: t[2])` xếp tại chỗ. Tham số `trips` và biến `trips` bên ngoài cùng trỏ tới một list. `return trips` trả về chính list đó, nên kết quả trông đúng là đã xếp, nhưng list gốc cũng đã bị đổi. Dòng in cuối vì thế ra thứ tự theo giá. `by_rating` cũng nhận list đã bị đổi này.

## 3. Nếu sửa thành `return trips.sort(key=...)`
`sort` trả `None`, nên `by_price` trả `None`. `codes(None)` báo `TypeError: 'NoneType' object is not iterable`. Lỗi xảy ra khi tính đối số của `print` đầu tiên, nên dòng đó không in ra gì. List gốc vẫn bị đổi.

## 4. `by_rating` hiện tại
| Chuyến | Khóa (điểm, giá) |
|---|---|
| FT105 | (4.6, 290) |
| FT103 | (4.6, 250) |
| FT102 | (4.8, 310) |
| FT108 | (4.9, 290) |
| FT101 | (4.8, 250) |
| FT110 | (4.6, 275) |

Sau `reverse=True`: FT108 (4.9, 290), FT102 (4.8, 310), FT101 (4.8, 250), FT105 (4.6, 290), FT110 (4.6, 275), FT103 (4.6, 250).

`reverse=True` đảo cả tuple, nên giá cũng giảm dần. Nhóm 4.8 và nhóm 4.6 điểm bị sai.

## 5. Khóa đúng
- `by_price`: `(t[2], t[1])`, tức giá tăng rồi giờ tăng.
- `by_rating`: `(-t[3], t[2])`, tức điểm giảm rồi giá tăng.

Đổi dấu điểm làm điểm cao thành số nhỏ hơn, nên xếp tăng dần là ra điểm giảm dần, còn giá vẫn tăng dần. Vì vậy không cần `reverse`.

## 6. Cách dùng hai lượt `sorted`
```python
theo_gia = sorted(trips, key=lambda t: t[2])                  # tiêu chí phụ
ket_qua = sorted(theo_gia, key=lambda t: t[3], reverse=True)  # tiêu chí chính
```
Đã chạy thử: FT108, FT101, FT102, FT103, FT110, FT105, trùng với khóa tuple. Cách này đúng vì `sorted` vẫn ổn định khi có `reverse=True`: các chuyến cùng điểm giữ thứ tự giá từ lượt trước.

## 7. Độ phức tạp
- Thời gian: O(n log n) trong trường hợp xấu nhất và trung bình; O(n) nếu dữ liệu đã gần như có thứ tự sẵn theo khóa (trường hợp tốt nhất).
- Bộ nhớ phụ: O(n) cho list mới, các khóa và vùng đệm khi trộn (Timsort).

## 8. Bộ dữ liệu thử
Mỗi chuyến: (mã, giờ, giá, điểm).

| Bộ | Dữ liệu | Mong đợi `by_price` / `by_rating` | Kết quả thật |
|---|---|---|---|
| Rỗng | `[]` | rỗng / rỗng | rỗng / rỗng |
| Một chuyến | A 08:00 200 4.5 | A / A | A / A |
| Ba chuyến cùng giá | A 09:00, B 05:00, C 07:00; đều 200, 4.5 | B, C, A / A, B, C | B, C, A / A, B, C |
| Ba chuyến cùng điểm | A 05:00 300, B 06:00 100, C 07:00 200; đều 4.5 | B, C, A / B, C, A | B, C, A / B, C, A |

Ở bộ cùng giá, `by_rating` giữ A, B, C vì cả điểm và giá đều bằng nhau. Cả bốn bộ đều không làm đổi list vào.